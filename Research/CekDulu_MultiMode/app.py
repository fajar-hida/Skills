import base64
import html
import os
import re
from pathlib import Path
from urllib.parse import quote
from uuid import uuid4

import gradio as gr

# ZeroGPU startup detector: mengikuti pola pada Research/CekDulu/app.py.
# Fungsi ini tidak menjalankan komputasi GPU; hanya memastikan Space
# mendeteksi decorator @spaces.GPU saat startup.
try:
    import spaces

    @spaces.GPU
    def _gpu_placeholder():
        return None

except ImportError:
    spaces = None

from affiliate_converter import buat_link_afiliasi


MODE_DISCOVERY = "Product Discovery"
MODE_RESEARCH = "Riset Produk"
SKIP = "__skip__"

# Format internasional tanpa "+" atau "0" di depan, contoh 6281234567890.
WHATSAPP_NUMBER = os.getenv("WHATSAPP_NUMBER", "628xxxxxxxxxx").strip()
AFFILIATE_ID = os.getenv("AFFILIATE_ID", "11346882224").strip()
LOGO_PATH = Path(__file__).parent / "logo.svg"


def load_logo_html():
    try:
        data = LOGO_PATH.read_bytes()
    except OSError:
        return None
    b64 = base64.b64encode(data).decode("ascii")
    return (
        '<div class="prc-logo">'
        f'<img src="data:image/svg+xml;base64,{b64}" alt="Product Reality Check">'
        "</div>"
    )


def validate_whatsapp_number(number: str) -> bool:
    return bool(re.fullmatch(r"\d{8,15}", number))


def clean_text(value) -> str:
    if value is None:
        return ""
    if isinstance(value, list):
        return ", ".join(str(item).strip() for item in value if str(item).strip())
    return str(value).strip()


def extract_url(text: str) -> str:
    """Ambil URL dari teks hasil copy-paste, termasuk teks Bagikan Shopee."""
    text = clean_text(text)
    match = re.search(r"""https?://[^\s<>"']+""", text, flags=re.IGNORECASE)
    if not match:
        match = re.search(
            r"""(?:[\w-]+\.)*(?:shopee\.co\.id|shp\.ee|shope\.ee)/[^\s<>"']+""",
            text,
            flags=re.IGNORECASE,
        )
        if not match:
            return text
        return "https://" + match.group(0).rstrip(".,;:)!?")
    return match.group(0).rstrip(".,;:)!?")


def error_result(message: str):
    panel = f'<div class="error-panel">{html.escape(message)}</div>'
    return panel, "", ""


def build_research_brief(
    research_mode,
    product_input,
    purchase_goal,
    problem_to_solve,
    budget,
    priority,
    concerns,
    allow_alternatives,
    additional_info,
):
    request_id = f"PRC-{uuid4().hex[:8].upper()}"

    if research_mode == MODE_DISCOVERY:
        product_section = f"""1. PRODUCT / CATEGORY DISCOVERY
Produk atau kategori yang dicari:
{clean_text(product_input)}

Product URL: Belum ada. Riset dimulai dari kebutuhan pembeli."""
        alternatives_text = (
            "Ya, boleh memperluas pencarian ke opsi terkait jika lebih sesuai"
            if allow_alternatives
            else "Tidak, prioritaskan produk atau kategori yang diminta"
        )
    else:
        product_section = f"""1. PRODUCT INFORMATION
Product URL: {clean_text(product_input)}"""
        alternatives_text = (
            "Ya, jika ada yang lebih sesuai"
            if allow_alternatives
            else "Tidak, fokus pada produk ini"
        )

    brief = f"""[CEK DULU - RESEARCH REQUEST]

Request ID: {request_id}
Research Mode: {research_mode}

{product_section}

2. USER CONTEXT
Purchase Goal:
{clean_text(purchase_goal)}

Problem to Solve / Avoid:
{clean_text(problem_to_solve) or "Not provided"}

3. BUYING PREFERENCES
Budget: {clean_text(budget) or "Not specified"}
Main Priority: {clean_text(priority) or "Not specified"}
Main Concerns: {clean_text(concerns) or "Not specified"}

4. ALTERNATIVE DISCOVERY
Willing to consider alternatives: {alternatives_text}

5. ADDITIONAL INFORMATION
{clean_text(additional_info) or "Not provided"}

---
Submitted through CekDulu.
The user will send this brief through WhatsApp.
"""
    return request_id, brief


def prefetch_affiliate(research_mode, product_input):
    """Prefetch affiliate hanya untuk mode Riset Produk."""
    if product_input == SKIP:
        return gr.skip(), gr.skip(), gr.skip(), gr.skip()
    if research_mode != MODE_RESEARCH:
        return "", "", "", gr.skip()

    raw = clean_text(product_input)
    if not raw:
        return "", "", "", gr.skip()

    url = extract_url(raw)
    field_update = url if url != raw else gr.skip()

    if not re.match(r"^https?://", url, flags=re.IGNORECASE):
        return (
            "",
            "",
            '<div class="prefetch-status warn">Link tidak dikenali. Pastikan memuat alamat produk.</div>',
            field_update,
        )

    try:
        converted = buat_link_afiliasi(url, AFFILIATE_ID, sub_id=["prc", "web"])
        return (
            converted["affiliate_link"],
            url,
            '<div class="prefetch-status ok">Link produk siap.</div>',
            field_update,
        )
    except Exception:
        return (
            "",
            "",
            '<div class="prefetch-status warn">Link belum bisa diperiksa, akan dicoba lagi saat Anda menekan tombol.</div>',
            field_update,
        )


def submit_request(
    research_mode,
    product_input,
    purchase_goal,
    problem_to_solve,
    budget,
    priority,
    concerns,
    allow_alternatives,
    additional_info,
    prefetched_aff="",
    prefetched_src="",
):
    purchase_goal = clean_text(purchase_goal)
    product_input = clean_text(product_input)

    if research_mode not in (MODE_DISCOVERY, MODE_RESEARCH):
        return error_result("Pilih jenis kebutuhan riset terlebih dahulu.")
    if not product_input:
        if research_mode == MODE_DISCOVERY:
            return error_result("Produk atau kategori yang ingin dicari wajib diisi.")
        return error_result("Link produk wajib diisi.")
    if not purchase_goal:
        return error_result("Tujuan penggunaan atau pembelian wajib diisi.")

    if research_mode == MODE_RESEARCH:
        product_url = extract_url(product_input)
        if not re.match(r"^https?://", product_url, flags=re.IGNORECASE):
            return error_result("Link produk harus diawali http:// atau https://.")
        product_input = product_url

    if not validate_whatsapp_number(WHATSAPP_NUMBER):
        return error_result(
            "Nomor WhatsApp tujuan belum dikonfigurasi. Atur WHATSAPP_NUMBER "
            "di Variables Hugging Face, contoh: 6281234567890."
        )

    request_id, brief = build_research_brief(
        research_mode,
        product_input,
        purchase_goal,
        problem_to_solve,
        budget,
        priority,
        concerns,
        allow_alternatives,
        additional_info,
    )

    affiliate_url = ""
    # Product Discovery tidak membuat atau memeriksa link affiliate.
    if research_mode == MODE_RESEARCH:
        if prefetched_aff and clean_text(prefetched_src) == product_input:
            affiliate_url = prefetched_aff
        else:
            try:
                converted = buat_link_afiliasi(
                    product_input, AFFILIATE_ID, sub_id=["prc", "web"]
                )
                affiliate_url = converted["affiliate_link"]
            except Exception as exc:
                return error_result(f"Gagal membuat link affiliate: {exc}")

    whatsapp_url = f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(brief, safe='')}"
    safe_id = html.escape(request_id)
    safe_wa = html.escape(whatsapp_url, quote=True)

    if affiliate_url:
        safe_aff = html.escape(affiliate_url, quote=True)
        product_action = f"""
        <a class="prc-btn secondary" href="{safe_aff}" target="_blank" rel="noopener noreferrer">
            Lihat halaman produk
        </a>
        """
        result_note = (
            "Pesan WhatsApp tidak terkirim otomatis. Periksa brief lalu tekan Kirim. "
            "Tautan halaman produk menggunakan link affiliate."
        )
    else:
        product_action = ""
        result_note = (
            "Pesan WhatsApp tidak terkirim otomatis. Periksa brief lalu tekan Kirim. "
            "Pada Product Discovery, riset dimulai dari kebutuhan dan kategori, "
            "tanpa mengubah input menjadi link affiliate."
        )

    result_html = f"""
    <div class="prc-result">
        <p><strong>Brief siap dikirim</strong><br>
        Kode permintaan: <strong>{safe_id}</strong></p>
        <a class="prc-btn primary" href="{safe_wa}" target="_blank" rel="noopener noreferrer">
            Kirim brief ke WA
        </a>
        {product_action}
        <p class="prc-note">{html.escape(result_note)}</p>
    </div>
    """
    return result_html, brief, affiliate_url


def update_mode_interface(research_mode):
    is_research = research_mode == MODE_RESEARCH
    if is_research:
        label = "Link produk"
        placeholder = "Tempel link produk Shopee"
    else:
        label = "Produk atau kategori yang dicari"
        placeholder = "Contoh: blender, smartphone, kursi ergonomis"

    return (
        gr.update(label=label, placeholder=placeholder, value=""),
        gr.update(visible=is_research),
        gr.update(value="", visible=is_research),
        gr.update(value=""),
        gr.update(value=""),
        gr.update(value=""),
        gr.update(value=""),
    )


# Debounce 600 ms. Event menerima [research_mode, product_input].
JS_DEBOUNCE = r"""
(...args) => {
    window.__cekDuluSeq = (window.__cekDuluSeq || 0) + 1;
    const mySeq = window.__cekDuluSeq;
    return new Promise((resolve) => {
        setTimeout(() => {
            const nextArgs = [...args];
            if (mySeq !== window.__cekDuluSeq) nextArgs[1] = '__skip__';
            resolve(nextArgs);
        }, 600);
    });
}
"""

JS_READ_CLIPBOARD = r"""
async () => {
    try {
        const text = await navigator.clipboard.readText();
        return (text || '').trim();
    } catch (error) {
        alert('Browser tidak mengizinkan akses clipboard. Tempel manual pada kolom link.');
        return '';
    }
}
"""


CUSTOM_CSS = """
.hidden-box { display: none !important; }
.prc-logo {
    display: flex;
    justify-content: center;
    padding: var(--size-4) var(--size-2) var(--size-2);
}
.prc-logo img {
    display: block;
    width: min(220px, 60vw);
    max-width: 100%;
    height: auto;
}
.prc-tagline, .prc-tagline * { text-align: center; }
.prc-result {
    border: 1px solid var(--border-color-primary);
    background: var(--background-fill-secondary);
    border-radius: var(--radius-lg);
    padding: var(--size-4);
}
.prc-result p { margin: 0 0 var(--size-2); }
.prc-btn {
    display: block;
    text-align: center;
    padding: var(--size-3);
    margin-top: var(--size-2);
    border-radius: var(--radius-lg);
    font-weight: 600;
    text-decoration: none !important;
}
.prc-btn.primary {
    background: var(--button-primary-background-fill);
    color: var(--button-primary-text-color) !important;
}
.prc-btn.secondary {
    background: var(--button-secondary-background-fill);
    color: var(--button-secondary-text-color) !important;
    border: 1px solid var(--button-secondary-border-color);
}
.prc-note {
    color: var(--body-text-color-subdued);
    font-size: var(--text-sm);
    margin-top: var(--size-3) !important;
}
.prefetch-status {
    font-size: var(--text-sm);
    color: var(--body-text-color-subdued);
}
.prefetch-status.ok { color: var(--color-accent); }
.error-panel {
    border: 1px solid var(--error-border-color);
    background: var(--error-background-fill);
    color: var(--error-text-color);
    border-radius: var(--radius-lg);
    padding: var(--size-3) var(--size-4);
}
"""

THEME = gr.themes.Default()


with gr.Blocks(
    title="Product Reality Check",
    analytics_enabled=False,
) as demo:
    logo_html = load_logo_html()
    if logo_html:
        gr.HTML(logo_html)
    else:
        gr.Markdown("# Cek dulu sebelum beli", elem_classes="prc-tagline")

    gr.Markdown(
        "Ekspektasi melukaimu.. cekDulu, CO kemudian.! <br> <br> "
        "Bantu cek manfaat, risiko, dan kekurangan produk pilihan Anda — "
        "hasil riset dikirim lewat WhatsApp.",
        elem_classes="prc-tagline",
    )

    # Pilihan mode baru. Product Discovery menjadi pilihan default.
    research_mode = gr.Radio(
        choices=[MODE_DISCOVERY, MODE_RESEARCH],
        value=MODE_DISCOVERY,
        label="Pilih kebutuhan riset",
    )

    gr.Markdown("### Produk yang ingin dicek")
    product_input = gr.Textbox(
        label="Produk atau kategori yang dicari",
        placeholder="Contoh: blender, smartphone, kursi ergonomis",
        lines=1,
        max_lines=3,
    )
    paste_button = gr.Button("Tempel link", size="sm", visible=False)
    prefetch_status = gr.HTML(visible=False)

    gr.Markdown("### Kebutuhan Anda")
    purchase_goal = gr.Textbox(
        label="Untuk apa produk ini dipakai?",
        placeholder="Contoh: Buat jus buah dan menghaluskan bumbu setiap hari.",
        lines=3,
    )
    problem_to_solve = gr.Textbox(
        label="Masalah yang ingin dihindari (opsional)",
        placeholder="Contoh: Blender lama cepat panas, bocor, atau sulit dibersihkan.",
        lines=2,
    )

    gr.Markdown("### Preferensi pembelian")
    budget = gr.Dropdown(
        choices=[
            "Di bawah Rp300.000",
            "Rp300.000–Rp500.000",
            "Rp500.000–Rp1.000.000",
            "Di atas Rp1.000.000",
            "Belum menentukan anggaran",
        ],
        label="Kisaran anggaran",
        value="Belum menentukan anggaran",
        filterable=False,
    )
    priority = gr.Dropdown(
        choices=[
            "Harga terjangkau",
            "Kualitas dan ketahanan",
            "Performa dan fitur",
            "Value for money",
            "Mudah digunakan",
        ],
        label="Hal yang paling Anda utamakan",
        value="Kualitas dan ketahanan",
        filterable=False,
    )
    allow_alternatives = gr.Checkbox(
        label="Boleh sarankan produk alternatif jika ada opsi yang lebih tepat",
        value=True,
    )

    with gr.Accordion("Hal yang Anda khawatirkan (opsional)", open=False):
        concerns = gr.CheckboxGroup(
            choices=[
                "Cepat rusak",
                "Tidak sesuai deskripsi",
                "Performa tidak sesuai klaim",
                "Terlalu mahal",
                "Sulit garansi atau suku cadang",
                "Banyak ulasan negatif",
                "Belum tahu risikonya",
            ],
            show_label=False,
        )

    gr.Markdown("### Catatan tambahan")
    additional_info = gr.Textbox(
        label="Detail lain yang perlu kami tahu? (opsional)",
        placeholder="Tuliskan informasi tambahan jika ada, misal ekspetasi anda terhadap produk.",
        lines=2,
    )
    gr.Markdown(
        "Setelah tombol ditekan, brief WhatsApp siap dikirim. "
        "Pesan tidak terkirim otomatis, Anda yang menekan Kirim."
    )

    submit_button = gr.Button("Siapkan brief", variant="primary", size="lg")
    result = gr.HTML()

    # Menyimpan URL affiliate/source hanya di mode Riset Produk.
    affiliate_url_box = gr.Textbox(elem_classes="hidden-box", show_label=False)
    source_url_box = gr.Textbox(elem_classes="hidden-box", show_label=False)

    with gr.Accordion("Lihat isi brief", open=False):
        brief_preview = gr.Textbox(
            label="Pratinjau brief",
            lines=12,
            interactive=False,
            buttons=["copy"],
        )

    gr.Markdown(
        "Riset dilakukan secara manual. Hasilnya akan dikirimkan ke chat WhatsApp Anda."
    )

    # Ubah label/placeholder kolom pertama dan tampil/sembunyikan kontrol link.
    # Input dan hasil sebelumnya dikosongkan agar data antarmode tidak tertukar.
    research_mode.change(
        fn=update_mode_interface,
        inputs=[research_mode],
        outputs=[
            product_input,
            paste_button,
            prefetch_status,
            affiliate_url_box,
            source_url_box,
            result,
            brief_preview,
        ],
        show_progress="hidden",
    )

    form_inputs = [
        research_mode,
        product_input,
        purchase_goal,
        problem_to_solve,
        budget,
        priority,
        concerns,
        allow_alternatives,
        additional_info,
    ]
    prefetch_inputs = [research_mode, product_input]
    prefetch_outputs = [
        affiliate_url_box,
        source_url_box,
        prefetch_status,
        product_input,
    ]

    # Ketik/paste: prefetch hanya bekerja jika Riset Produk yang dipilih.
    product_input.input(
        fn=prefetch_affiliate,
        inputs=prefetch_inputs,
        outputs=prefetch_outputs,
        js=JS_DEBOUNCE,
        show_progress="hidden",
        trigger_mode="always_last",
    )

    # Blur/Enter: pastikan link diperiksa pada mode Riset Produk.
    for event in (product_input.blur, product_input.submit):
        event(
            fn=prefetch_affiliate,
            inputs=prefetch_inputs,
            outputs=prefetch_outputs,
            show_progress="hidden",
        )

    # Tombol tempel hanya terlihat di mode Riset Produk.
    paste_button.click(
        fn=None,
        inputs=None,
        outputs=[product_input],
        js=JS_READ_CLIPBOARD,
    ).then(
        fn=prefetch_affiliate,
        inputs=prefetch_inputs,
        outputs=prefetch_outputs,
        show_progress="hidden",
    )

    submit_button.click(
        fn=submit_request,
        inputs=form_inputs + [affiliate_url_box, source_url_box],
        outputs=[result, brief_preview, affiliate_url_box],
        show_progress="hidden",
    )


if __name__ == "__main__":
    demo.launch(theme=THEME, css=CUSTOM_CSS)
