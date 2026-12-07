import base64
import html
import os
import re
from pathlib import Path
from urllib.parse import quote
from uuid import uuid4

import gradio as gr

# Konverter link affiliate (simpan kode converter Anda sebagai affiliate_converter.py)
from affiliate_converter import buat_link_afiliasi

# ZeroGPU placeholder (Space ini berjalan di ZeroGPU, tetapi tidak memakai GPU).
try:
    import spaces

    @spaces.GPU
    def _gpu_placeholder():
        return None

except ImportError:
    pass


# Atur di Hugging Face Space Settings > Variables.
# Format internasional tanpa "+" atau "0" di depan, contoh: 6281234567890.
WHATSAPP_NUMBER = os.getenv("WHATSAPP_NUMBER", "628xxxxxxxxxx").strip()

# Affiliate ID Shopee Anda (angka). Bisa diganti lewat Variables di Space.
AFFILIATE_ID = os.getenv("AFFILIATE_ID", "11346882224").strip()


# Logo: letakkan file "logo.svg" di folder yang sama dengan app.py.
# Jika file tidak ada, judul teks dipakai sebagai cadangan.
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
        return ", ".join(str(i).strip() for i in value if str(i).strip())
    return str(value).strip()


SKIP = "__skip__"  # penanda dari JS: panggilan ini sudah digantikan input yang lebih baru


def extract_url(text: str) -> str:
    """Ambil URL dari teks hasil copy-paste.

    Menangani teks 'Bagikan' Shopee (ada kalimat + link), spasi/baris baru,
    tanda baca di ujung, dan link tanpa http(s)://.
    """
    text = clean_text(text)
    m = re.search(r"https?://[^\s<>\"']+", text, flags=re.IGNORECASE)
    if not m:
        m = re.search(
            r"(?:[\w-]+\.)*(?:shopee\.co\.id|shp\.ee|shope\.ee)/[^\s<>\"']+",
            text,
            flags=re.IGNORECASE,
        )
        if not m:
            return text
        return "https://" + m.group(0).rstrip(".,;:)!?")
    return m.group(0).rstrip(".,;:)!?")


def build_research_brief(
    product_url, purchase_goal, problem_to_solve,
    budget, priority, concerns, allow_alternatives, additional_info,
):
    request_id = f"PRC-{uuid4().hex[:8].upper()}"

    brief = f"""[PRODUCT REALITY CHECK - RESEARCH REQUEST]

Request ID: {request_id}

1. PRODUCT INFORMATION
Product URL: {clean_text(product_url)}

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
Willing to consider alternatives: {clean_text(allow_alternatives) or "Not specified"}

5. ADDITIONAL INFORMATION
{clean_text(additional_info) or "Not provided"}

---
Submitted through Product Reality Check.
The user will send this brief through WhatsApp.
"""
    return request_id, brief


def error_result(message: str):
    """Tampilkan error sebagai panel; URL affiliate dikosongkan (tab ditutup oleh JS)."""
    panel = f'<div class="error-panel">{html.escape(message)}</div>'
    return panel, "", ""


def prefetch_affiliate(product_url):
    """Dipanggil saat user mengetik/paste/selesai mengisi link produk.

    Return: (url_affiliate, url_sumber, status_html, isi_kolom_link)
    """
    if product_url == SKIP:
        return gr.skip(), gr.skip(), gr.skip(), gr.skip()

    raw = clean_text(product_url)
    if not raw:
        return "", "", "", gr.skip()

    url = extract_url(raw)
    # Rapikan isi kolom jika user paste teks panjang (mis. teks "Bagikan")
    field_update = url if url != raw else gr.skip()

    if not re.match(r"^https?://", url, flags=re.IGNORECASE):
        return "", "", '<div class="prefetch-status warn">Link tidak dikenali. Pastikan memuat alamat produk.</div>', field_update
    try:
        hasil = buat_link_afiliasi(url, AFFILIATE_ID, sub_id=["prc", "web"])
        return (
            hasil["affiliate_link"],
            url,
            '<div class="prefetch-status ok">Link produk siap.</div>',
            field_update,
        )
    except Exception:
        # Gagal di sini tidak fatal: konversi diulang saat tombol ditekan.
        return "", "", '<div class="prefetch-status warn">Link belum bisa diperiksa, akan dicoba lagi saat Anda menekan tombol.</div>', field_update


def submit_request(
    product_url, purchase_goal, problem_to_solve,
    budget, priority, concerns, allow_alternatives, additional_info,
    prefetched_aff="", prefetched_src="",
):
    purchase_goal = clean_text(purchase_goal)
    product_url = extract_url(product_url)

    if not product_url:
        return error_result("Link produk wajib diisi.")
    if not purchase_goal:
        return error_result("Tujuan pembelian wajib diisi.")
    if not re.match(r"^https?://", product_url, flags=re.IGNORECASE):
        return error_result("Link produk harus diawali http:// atau https://.")
    if not validate_whatsapp_number(WHATSAPP_NUMBER):
        return error_result(
            "Nomor WhatsApp tujuan belum dikonfigurasi. Atur WHATSAPP_NUMBER "
            "di Variables Hugging Face, contoh: 6281234567890."
        )

    alternatives_text = (
        "Ya, jika ada yang lebih sesuai"
        if allow_alternatives
        else "Tidak, fokus pada produk ini"
    )

    request_id, brief = build_research_brief(
        product_url, purchase_goal, problem_to_solve,
        budget, priority, concerns, alternatives_text, additional_info,
    )

    # ---- Konversi link produk -> link affiliate ----
    if prefetched_aff and clean_text(prefetched_src) == product_url:
        # Sudah dikonversi saat user mengisi link: pakai langsung.
        affiliate_url = prefetched_aff
    else:
        try:
            hasil = buat_link_afiliasi(product_url, AFFILIATE_ID, sub_id=["prc", "web"])
            affiliate_url = hasil["affiliate_link"]
        except Exception as exc:
            return error_result(f"Gagal membuat link affiliate: {exc}")

    whatsapp_url = f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(brief, safe='')}"
    safe_id = html.escape(request_id)
    safe_wa = html.escape(whatsapp_url, quote=True)
    safe_aff = html.escape(affiliate_url, quote=True)

    result_html = f"""
    <div class="prc-result">
        <p><strong>Brief siap dikirim</strong><br>
        Kode permintaan: <strong>{safe_id}</strong></p>
        <a class="prc-btn primary" href="{safe_wa}" target="_blank" rel="noopener noreferrer">
            Kirim brief ke WA
        </a>
        <a class="prc-btn secondary" href="{safe_aff}" target="_blank" rel="noopener noreferrer">
            Buka halaman produk lagi
        </a>
        <p class="prc-note">
            Halaman produk dibuka di tab baru agar Anda bisa melihat detailnya. Jika tidak terbuka, klik "Buka halaman produk lagi". Pesan WhatsApp tidak terkirim otomatis — silakan cek lalu tekan Kirim.
        </p>
    </div>
    """
    return result_html, brief, affiliate_url


# Android: bungkus link affiliate menjadi intent:// agar langsung membuka app Shopee.
# Jika app tidak terpasang, Chrome otomatis jatuh ke link asli (browser_fallback_url).
# iOS/desktop: tetap link biasa (iOS membuka app lewat universal link Shopee).
JS_LAUNCH_FN = """
    const prcLaunch = (aff) => {
        const ua = navigator.userAgent || '';
        if (/Android/i.test(ua)) {
            try {
                const u = new URL(aff);
                return 'intent://' + u.host + u.pathname + u.search +
                    '#Intent;scheme=https;package=com.shopee.id;' +
                    'S.browser_fallback_url=' + encodeURIComponent(aff) + ';end';
            } catch (e) {}
        }
        return aff;
    };
"""

# JS saat tombol ditekan (masih dalam "user gesture"):
# - Jika link affiliate sudah siap (hasil prefetch) dan cocok dengan URL saat ini,
#   langsung buka di tab baru. Tidak ada tab kosong.
# - Jika belum siap, buka tab sementara agar tidak diblokir popup blocker,
#   lalu diarahkan setelah server selesai.
JS_OPEN_TAB = """
(...args) => {
    /*LAUNCH*/
    const raw = (args[0] || '').trim();
    const m = raw.match(/https?:\\/\\/[^\\s<>"']+/i);
    const url = m ? m[0].replace(/[.,;:)!?]+$/, '') : raw;
    args[0] = url;
    const goal = (args[1] || '').trim();
    const aff = (args[8] || '').trim();
    const src = (args[9] || '').trim();
    window.__prcTab = null;
    window.__prcOpened = false;
    if (url && goal && /^https?:\\/\\//i.test(url)) {
        try {
            if (aff && src === url) {
                window.open(prcLaunch(aff), '_blank');
                window.__prcOpened = true;
            } else {
                const w = window.open('', '_blank');
                if (w) {
                    w.document.write('<title>Memuat...</title><body style="font-family:sans-serif;padding:24px">Menyiapkan link produk...</body>');
                    window.__prcTab = w;
                }
            }
        } catch (e) {}
    }
    return args;
}
"""

# Debounce: tunggu user berhenti mengetik/paste sebelum konversi dijalankan.
JS_DEBOUNCE = """
(u) => {
    window.__prcSeq = (window.__prcSeq || 0) + 1;
    const my = window.__prcSeq;
    return new Promise((resolve) => {
        setTimeout(() => resolve(my === window.__prcSeq ? u : '__skip__'), 600);
    });
}
"""

# Tombol "Tempel": baca clipboard (butuh izin browser; jika ditolak, paste manual).
JS_READ_CLIPBOARD = """
async () => {
    try {
        const t = await navigator.clipboard.readText();
        return (t || '').trim();
    } catch (e) {
        alert('Browser tidak mengizinkan akses clipboard. Tempel manual dengan menekan lama pada kolom link.');
        return '';
    }
}
"""

# JS setelah server selesai: hanya bekerja jika tab belum dibuka langsung.
JS_REDIRECT_TAB = """
(url) => {
    /*LAUNCH*/
    if (window.__prcOpened) { window.__prcOpened = false; return; }
    const w = window.__prcTab;
    window.__prcTab = null;
    if (url) {
        if (w && !w.closed) { w.location.href = prcLaunch(url); }
        else { window.open(prcLaunch(url), '_blank'); }
    } else if (w && !w.closed) {
        w.close();
    }
}
"""

JS_OPEN_TAB = JS_OPEN_TAB.replace("/*LAUNCH*/", JS_LAUNCH_FN)
JS_REDIRECT_TAB = JS_REDIRECT_TAB.replace("/*LAUNCH*/", JS_LAUNCH_FN)


# CSS minimal: hanya yang fungsional, memakai variabel bawaan tema Gradio
# sehingga otomatis mengikuti mode terang/gelap.
CUSTOM_CSS = """
.hidden-box { display: none !important; }

/* Logo: rata tengah, mengecil otomatis di layar sempit */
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
    display: block; text-align: center;
    padding: var(--size-3); margin-top: var(--size-2);
    border-radius: var(--radius-lg);
    font-weight: 600; text-decoration: none !important;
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
.prc-note { color: var(--body-text-color-subdued); font-size: var(--text-sm); margin-top: var(--size-3) !important; }

.prefetch-status { font-size: var(--text-sm); color: var(--body-text-color-subdued); }
.prefetch-status.ok { color: var(--color-accent); }

.error-panel {
    border: 1px solid var(--error-border-color);
    background: var(--error-background-fill);
    color: var(--error-text-color);
    border-radius: var(--radius-lg);
    padding: var(--size-3) var(--size-4);
}
"""

# Tema bawaan Gradio. (Di Gradio 6, tema dipasang lewat demo.launch(theme=...),
# bukan lagi gr.Blocks(theme=...).)
THEME = gr.themes.Default()


with gr.Blocks(title="Product Reality Check", analytics_enabled=False) as demo:
    logo_html = load_logo_html()
    if logo_html:
        gr.HTML(logo_html)
    else:
        gr.Markdown("# Cek dulu sebelum beli", elem_classes="prc-tagline")
    gr.Markdown(
        "Ekspektasi melukaimu.. cekDulu, CO kemudian.! <br> <br> "
        "Bantu cek manfaat, risiko, dan kekurangan produk pilihan Anda — hasil riset dikirim lewat WhatsApp.",
        elem_classes="prc-tagline",
    )

    gr.Markdown("### Produk yang ingin dicek")
    product_url = gr.Textbox(
        label="Link produk",
        placeholder="Tempel link produk Shopee",
        lines=1,
        max_lines=3,
    )
    paste_button = gr.Button("Tempel link", size="sm")
    prefetch_status = gr.HTML()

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
        "Saat tombol ditekan, halaman produk akan ikut dibuka di tab baru untuk validasi halaman produk. "
        "dan pesan WhatsApp siap dikirimkan oleh Anda (bukan terkirim otomatis)."
    )

    submit_button = gr.Button("Buka produk & siapkan brief", variant="primary", size="lg")

    result = gr.HTML()
    # Menyimpan URL affiliate untuk dibaca JS (disembunyikan lewat CSS)
    affiliate_url_box = gr.Textbox(elem_classes="hidden-box", show_label=False)
    source_url_box = gr.Textbox(elem_classes="hidden-box", show_label=False)

    with gr.Accordion("Lihat isi brief", open=False):
        brief_preview = gr.Textbox(
            label="Pratinjau brief",
            lines=12,
            interactive=False,
            buttons=["copy"],
        )

    gr.Markdown("Riset dilakukan secara manual. Hasilnya akan dikirimkan ke chat WhatsApp Anda.")

    form_inputs = [
        product_url, purchase_goal, problem_to_solve,
        budget, priority, concerns, allow_alternatives,
        additional_info,
    ]

    prefetch_outputs = [affiliate_url_box, source_url_box, prefetch_status, product_url]

    # Paste/ketik: konversi dijalankan setelah user berhenti (debounce 600 ms)
    product_url.input(
        fn=prefetch_affiliate,
        inputs=[product_url],
        outputs=prefetch_outputs,
        js=JS_DEBOUNCE,
        show_progress="hidden",
        trigger_mode="always_last",
    )
    # Keluar kolom / Enter: pastikan konversi selesai
    for evt in (product_url.blur, product_url.submit):
        evt(
            fn=prefetch_affiliate,
            inputs=[product_url],
            outputs=prefetch_outputs,
            show_progress="hidden",
        )
    # Tombol tempel: isi kolom dari clipboard lalu konversi
    paste_button.click(
        fn=None,
        inputs=None,
        outputs=[product_url],
        js=JS_READ_CLIPBOARD,
    ).then(
        fn=prefetch_affiliate,
        inputs=[product_url],
        outputs=prefetch_outputs,
        show_progress="hidden",
    )

    submit_button.click(
        fn=submit_request,
        inputs=form_inputs + [affiliate_url_box, source_url_box],
        outputs=[result, brief_preview, affiliate_url_box],
        js=JS_OPEN_TAB,
    ).then(
        fn=None,
        inputs=[affiliate_url_box],
        outputs=None,
        js=JS_REDIRECT_TAB,
    )


if __name__ == "__main__":
    demo.launch(theme=THEME, css=CUSTOM_CSS)