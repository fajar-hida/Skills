import hashlib
import html
import json
import re
import time
from typing import Iterable, Optional, Union
from urllib.parse import (
    parse_qs,
    quote,
    unquote,
    urlencode,
    urljoin,
    urlparse,
    urlunparse,
)

import requests

# ================= KONFIGURASI RESMI SHOPEE INDONESIA =================
SHOPEE_AN_REDIR_URL = "https://s.shopee.co.id/an_redir"
SHOPEE_OPEN_API_URL = "https://open-api.affiliate.shopee.co.id/graphql"

SHORT_DOMAINS = frozenset({
    "id.shp.ee",
    "s.shopee.co.id",
    "shope.ee",
    "shp.ee",
})

# Parameter tracking/iklan yang wajib dibuang agar tidak menimpa atribusi
TRACKING_PARAMS = frozenset({
    "smtt",
    "fromSource",
    "from_source",
    "uls_trackid",
    "utm_source",
    "utm_medium",
    "utm_campaign",
    "utm_content",
    "utm_term",
    "utm_id",
    "affiliate_id",
    "sub_id",
    "sp_atk",
    "xptdk",
    "gads_t_sig",
    "af_siteid",
    "pid",
    "c",
    "mmp_pid",
    "is_from_login",
    "evcode",
    "deep_and_deferred",
    "__mobile__",
})

BLOCKED_PATH_PREFIXES = ("/verify", "/buyer/login", "/account/login")


def get_host(netloc: str) -> str:
  return netloc.split(":")[0].strip().lower()


def is_valid_shopee_host(netloc: str) -> bool:
  host = get_host(netloc)
  return host == "shopee.co.id" or host.endswith(".shopee.co.id")


def is_product_path(path: str) -> bool:
  return bool(
      re.search(r"-i\.\d+\.\d+", path)
      or re.search(r"/product/\d+/\d+", path)
      or re.fullmatch(r"/[^/]+/\d+/\d+/?", path)
  )


def format_sub_ids(
    sub_id: Optional[Union[str, Iterable[str]]],
) -> tuple[str, list[str]]:
  """Menstandarkan sub_id sesuai aturan Shopee Affiliate:

  - Maksimal 5 segmen dipisahkan tanda hubung (-) - Hanya karakter alfanumerik
  (A-Z, a-z, 0-9) per segmen
  """
  if not sub_id:
    return "", []

  if isinstance(sub_id, str):
    raw_parts = re.split(r"[-_\s,]+", sub_id.strip())
  else:
    raw_parts = [str(part).strip() for part in sub_id]

  clean_parts: list[str] = []
  for part in raw_parts:
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", part)
    if cleaned:
      clean_parts.append(cleaned)
    if len(clean_parts) == 5:
      break

  return "-".join(clean_parts), clean_parts


def extract_url_from_html(html_text: str, base_url: str) -> Optional[str]:
  """Fallback parser jika shortlink tertahan di halaman HTML/JS."""
  # 1. Cek origin_link yang ter-encode di JS/HTML
  m_origin = re.search(
      r'origin_link=(https%3A%2F%2F[^&"\'\s<>]+)', html_text, re.IGNORECASE
  )
  if m_origin:
    return unquote(m_origin.group(1))

  # 2. Cek meta refresh
  m_meta = re.search(
      r'<meta[^>]+http-equiv=["\']refresh["\'][^>]+content=["\'][^"\']*url=([^"\'>\s]+)',
      html_text,
      re.IGNORECASE,
  )
  if m_meta:
    return urljoin(base_url, html.unescape(m_meta.group(1)))

  # 3. Cek canonical URL
  m_canon = re.search(
      r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)["\']',
      html_text,
      re.IGNORECASE,
  )
  if m_canon:
    cand = html.unescape(m_canon.group(1))
    parsed_cand = urlparse(cand)
    if is_valid_shopee_host(parsed_cand.netloc) and parsed_cand.path not in (
        "",
        "/",
    ):
      return cand

  # 4. Cari URL shopee.co.id di JS/JSON (unescape slash terlebih dahulu)
  normalized_text = (
      html_text.replace(r"\/", "/")
      .replace(r"\u002F", "/")
      .replace(r"\u002f", "/")
  )
  candidates = re.findall(
      r'https://(?:[a-z0-9-]+\.)?shopee\.co\.id/[^\s"\'<>\\)]+',
      normalized_text,
      re.IGNORECASE,
  )
  for cand in candidates:
    cand = html.unescape(cand).rstrip(".,;:")
    p = urlparse(cand)
    if p.path in ("", "/") or p.path.startswith(BLOCKED_PATH_PREFIXES):
      continue
    if re.search(
        r"\.(?:js|css|png|jpg|jpeg|gif|svg|ico|woff2?)(?:\?|$)",
        p.path,
        re.IGNORECASE,
    ):
      continue
    return cand

  return None


RESOLVER_VERSION = "resolver-v2"

UA_PROFILES = [
    (
        "Mozilla/5.0 (Linux; Android 13; SM-S918B) AppleWebKit/537.36"
        " (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36"
    ),
    (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        " (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    ),
    "facebookexternalhit/1.1 (+http://www.facebook.com/externalhit_uatext.php)",
    "WhatsApp/2.23.20.0 A",
]


def _resolve_with_ua(url: str, user_agent: str, timeout: int, max_hops: int,
                     diag: list) -> str:
  """Melacak redirect shortlink step-by-step dengan satu User-Agent."""
  current_url = url.strip()
  headers = {
      "User-Agent": user_agent,
      "Accept": (
          "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"
      ),
      "Accept-Language": "id-ID,id;q=0.9,en-US;q=0.8",
  }

  with requests.Session() as session:
    for _ in range(max_hops):
      parsed = urlparse(current_url)
      host = get_host(parsed.netloc)
      query_params = parse_qs(parsed.query)

      if "universal-link" in parsed.path or "an_redir" in parsed.path:
        if "origin_link" in query_params:
          current_url = query_params["origin_link"][0]
          continue
        if "redir" in query_params:
          current_url = query_params["redir"][0]
          continue
        if parsed.path.startswith("/universal-link/") and is_product_path(
            parsed.path
        ):
          return current_url

      if parsed.scheme.startswith("shopee"):
        for key in ("origin_link", "url", "web_url"):
          if key in query_params:
            current_url = query_params[key][0]
            break
        else:
          if "shopid" in query_params and "itemid" in query_params:
            shop_id = query_params["shopid"][0]
            item_id = query_params["itemid"][0]
            return f"https://shopee.co.id/product/{shop_id}/{item_id}"
          break
        continue

      # s.shopee.co.id adalah SHORTLINK: jangan dianggap halaman tujuan.
      if (
          is_valid_shopee_host(host)
          and host not in SHORT_DOMAINS
          and "universal-link" not in parsed.path
      ):
        return current_url

      if host not in SHORT_DOMAINS and "universal-link" not in parsed.path:
        return current_url

      try:
        res = session.get(
            current_url,
            headers=headers,
            allow_redirects=False,
            timeout=timeout,
        )
      except requests.RequestException as exc:
        diag.append(f"{host}: {type(exc).__name__}")
        return current_url

      diag.append(f"{host}: HTTP {res.status_code}")

      if res.status_code in (301, 302, 303, 307, 308):
        location = res.headers.get("Location")
        if not location:
          break
        current_url = urljoin(current_url, location)
        continue

      extracted = extract_url_from_html(res.text, current_url)
      if extracted and extracted != current_url:
        current_url = extracted
        continue

      break

  return current_url


def resolve_shopee_url(url: str, timeout: int = 10, max_hops: int = 8) -> str:
  """Melacak redirect shortlink. Mencoba beberapa User-Agent bila gagal."""
  diag: list[str] = []
  last = url.strip()
  for ua in UA_PROFILES:
    last = _resolve_with_ua(url, ua, timeout, max_hops, diag)
    if get_host(urlparse(last).netloc) not in SHORT_DOMAINS:
      return last
    diag.append("| ganti User-Agent |")

  if get_host(urlparse(last).netloc) in SHORT_DOMAINS:
    raise RuntimeError(
        f"[{RESOLVER_VERSION}] Shopee tidak mengembalikan halaman tujuan"
        f" untuk {url}. Log: {' '.join(diag)}"
    )
  return last


def normalize_shopee_url(url: str, _depth: int = 0) -> str:
  """Membersihkan URL tujuan Shopee agar valid sebagai origin_link."""
  if _depth > 5:
    raise ValueError("Pengalihan origin_link melebihi batas maksimum.")

  parsed = urlparse(url.strip())
  host = get_host(parsed.netloc)
  query_params = parse_qs(parsed.query, keep_blank_values=False)

  # Ekstrak wrapper universal-link / an_redir
  if "universal-link" in parsed.path or "an_redir" in parsed.path:
    if "origin_link" in query_params:
      return normalize_shopee_url(query_params["origin_link"][0], _depth + 1)
    if "redir" in query_params:
      return normalize_shopee_url(query_params["redir"][0], _depth + 1)
    if parsed.path.startswith("/universal-link/"):
      parsed = parsed._replace(path=parsed.path.replace("/universal-link", "", 1))

  if host in SHORT_DOMAINS:
    raise ValueError(
        f"Shortlink tidak dapat di-resolve ke halaman tujuan: {url}"
    )

  if not is_valid_shopee_host(host):
    raise ValueError(f"Domain bukan Shopee Indonesia yang valid: {host}")

  if parsed.path.startswith(BLOCKED_PATH_PREFIXES):
    raise ValueError(
        f"Akses tertahan di halaman verifikasi/login Shopee: {url}"
    )

  # Halaman produk standar: hapus seluruh query parameter
  if is_product_path(parsed.path):
    clean_query = ""
    m_new = re.fullmatch(r"/([^/]+)/(\d+)/(\d+)/?", parsed.path)
    if m_new and m_new.group(1) != "product":
      parsed = parsed._replace(path=f"/product/{m_new.group(2)}/{m_new.group(3)}")
  else:
    # Halaman non-produk (misal sv.shopee.co.id / pencarian / toko):
    # hapus parameter tracking, pertahankan parameter fungsional
    clean_params = {
        k: v for k, v in query_params.items() if k not in TRACKING_PARAMS
    }
    clean_query = urlencode(clean_params, doseq=True)

  return urlunparse(
      (parsed.scheme or "https", host, parsed.path, "", clean_query, "")
  )


# ================= METODE 1: LINK WRAPPING RESMI (an_redir) =================
def buat_link_afiliasi(
    raw_url: str,
    affiliate_id: str,
    sub_id: Optional[Union[str, Iterable[str]]] = None,
) -> dict:
  """Menghasilkan link afiliasi standar resmi Shopee Indonesia:

  https://s.shopee.co.id/an_redir?origin_link=...&affiliate_id=...&sub_id=...
  """
  aff_id_clean = str(affiliate_id).strip()
  if not aff_id_clean.isdigit():
    raise ValueError("affiliate_id harus berupa angka yang valid.")

  resolved = resolve_shopee_url(raw_url)
  clean_target = normalize_shopee_url(resolved)

  encoded_url = quote(clean_target, safe="")
  affiliate_link = (
      f"{SHOPEE_AN_REDIR_URL}?origin_link={encoded_url}"
      f"&affiliate_id={aff_id_clean}"
  )

  sub_id_str, sub_id_list = format_sub_ids(sub_id)
  if sub_id_str:
    affiliate_link += f"&sub_id={quote(sub_id_str, safe='-')}"

  return {
      "target_bersih": clean_target,
      "sub_id_terformat": sub_id_str,
      "sub_ids": sub_id_list,
      "affiliate_link": affiliate_link,
  }


# ================= METODE 2: OPEN API RESMI (generateShortLink) =================
def buat_shortlink_open_api(
    raw_url: str,
    app_id: str,
    secret: str,
    sub_id: Optional[Union[str, Iterable[str]]] = None,
    timeout: int = 10,
) -> dict:
  """Menghasilkan shortlink resmi berbentuk https://s.shopee.co.id/xxxxxxx

  melalui Shopee Affiliate Open API (membutuhkan App ID & Secret dari
  dashboard affiliate.shopee.co.id).
  """
  resolved = resolve_shopee_url(raw_url)
  clean_target = normalize_shopee_url(resolved)
  sub_id_str, sub_id_list = format_sub_ids(sub_id)

  graphql_query = (
      "mutation GenerateShortLink($originUrl: String!, $subIds: [String!]) {"
      " generateShortLink(input: { originUrl: $originUrl, subIds: $subIds })"
      " { shortLink } }"
  )

  body = {
      "query": graphql_query,
      "variables": {
          "originUrl": clean_target,
          "subIds": sub_id_list,
      },
  }
  payload = json.dumps(body, separators=(",", ":"), ensure_ascii=False)
  timestamp = int(time.time())
  factor = f"{app_id}{timestamp}{payload}{secret}"
  signature = hashlib.sha256(factor.encode("utf-8")).hexdigest()

  headers = {
      "Content-Type": "application/json",
      "Authorization": (
          f"SHA256 Credential={app_id}, Timestamp={timestamp},"
          f" Signature={signature}"
      ),
  }

  resp = requests.post(
      SHOPEE_OPEN_API_URL,
      data=payload.encode("utf-8"),
      headers=headers,
      timeout=timeout,
  )
  resp.raise_for_status()
  data = resp.json()

  if data.get("errors"):
    raise RuntimeError(f"Shopee Open API Error: {data['errors']}")

  return {
      "target_bersih": clean_target,
      "sub_id_terformat": sub_id_str,
      "sub_ids": sub_id_list,
      "short_link": data["data"]["generateShortLink"]["shortLink"],
  }


# ================= UJI COBA =================
if __name__ == "__main__":
  AFF_ID = "11346882224"  # Ganti dengan Affiliate ID Anda

  urls_test = [
      "https://id.shp.ee/eqxGjS2t"
  ]

  for u in urls_test:
    try:
      hasil = buat_link_afiliasi(u, AFF_ID, sub_id="video_share")
      print("Input :", u)
      print("Target:", hasil["target_bersih"])
      print("SubID :", hasil["sub_id_terformat"])
      print("Hasil :", hasil["affiliate_link"])
    except Exception as e:
      print("Input :", u)
      print("Error :", e)
    print("-" * 60)

  # Contoh jika ingin menggunakan Open API resmi (uncomment jika punya App ID & Secret):
  # api_hasil = buat_shortlink_open_api(
  #     "https://id.shp.ee/0ooc6mwe",
  #     app_id="APP_ID_ANDA",
  #     secret="SECRET_ANDA",
  #     sub_id=["video", "share", "campaign1"],
  # )
  # print("Shortlink API:", api_hasil["short_link"])