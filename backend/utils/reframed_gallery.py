import contextlib
import html
import os
import re
import urllib.parse

import requests
from werkzeug.utils import secure_filename

# Matches the ceiling the upload form applies, so an import cannot slip past it.
MAX_ARTWORK_BYTES = int(os.environ.get("MAX_UPLOAD_SIZE_BYTES", str(20 * 1024 * 1024)))


CDN_ROOT = "https://cdn.reframed.gallery/"

# webp is left out on purpose: the rest of the app only accepts png and jpeg, so a
# webp import would land a file that can be neither shown, sent nor deleted.
_CDN_PATTERN = re.compile(
    r'https://cdn\.reframed\.gallery/(?:cdn-cgi/image/[^/]+/)?(originals/[^\s"\'<>)]+?\.(?:jpg|jpeg|png))',
    re.IGNORECASE,
)


def extract_cdn_urls(html_content):
    """Every full-size artwork address on a page, once each, in page order."""
    cleaned_html = html.unescape(html_content).replace(r'\/', '/')
    paths = dict.fromkeys(_CDN_PATTERN.findall(cleaned_html))
    return [CDN_ROOT + path for path in paths]


def extract_cdn_url(html_content):
    urls = extract_cdn_urls(html_content)
    return urls[0] if urls else None


def _checked_page_url(gallery_url):
    if not isinstance(gallery_url, str) or not gallery_url.strip():
        raise ValueError("A Reframed gallery URL is required")

    # The address is typed in by hand and this app has no login, so the fetch is kept
    # on Reframed rather than pointed at anything the server itself can reach.
    parsed = urllib.parse.urlsplit(gallery_url.strip())
    host = (parsed.hostname or "").lower()
    if parsed.scheme not in ("http", "https") or not (
        host == "reframed.gallery" or host.endswith(".reframed.gallery")
    ):
        raise ValueError("That is not a Reframed gallery address")
    return parsed


def is_artwork_page(gallery_url):
    """True for one artwork's page (/<artist>/<artwork>).

    Such a page also shows related artworks, so only its first one is the artwork
    itself. A collection or artist page lists the artworks the person wants.
    """
    segments = [s for s in urllib.parse.urlsplit(gallery_url.strip()).path.split("/") if s]
    return len(segments) == 2 and segments[0].lower() != "collections"


def list_reframed_artworks(gallery_url):
    """Full-size addresses of the artworks a Reframed page is about.

    One for an artwork page, all of them for a collection or artist page.
    """
    _checked_page_url(gallery_url)
    response = requests.get(gallery_url.strip(), timeout=15)
    response.raise_for_status()
    urls = extract_cdn_urls(response.text)
    if not urls:
        raise ValueError("Could not find artwork in the Reframed gallery page")
    return urls[:1] if is_artwork_page(gallery_url) else urls


def get_image_from_reframed_gallery(gallery_url, location=None):
    """Download the first artwork from a Reframed gallery page.

    Returns the downloaded filename. Errors are raised so an API caller can return
    an appropriate response instead of treating a failed download as a success.
    """
    return download_reframed_artwork(list_reframed_artworks(gallery_url)[0], location)


def download_reframed_artwork(cdn_url, location=None):
    """Download one full-size artwork from the Reframed CDN; returns its filename."""
    # The address comes back from the browser, so it is held to the CDN again here.
    if not isinstance(cdn_url, str) or not _CDN_PATTERN.fullmatch(cdn_url.strip()):
        raise ValueError("That is not a Reframed artwork address")
    cdn_url = cdn_url.strip()

    raw_filename = urllib.parse.unquote(urllib.parse.urlsplit(cdn_url).path.rsplit("/", 1)[-1])
    filename = secure_filename(raw_filename)
    if not filename:
        raise ValueError("The artwork has an invalid filename")

    save_directory = location or os.getcwd()
    os.makedirs(save_directory, exist_ok=True)
    save_path = os.path.join(save_directory, filename)
    # Already imported: re-downloading would only risk the file other rows point at.
    if os.path.isfile(save_path):
        return filename
    part_path = save_path + ".part"

    img_response = requests.get(cdn_url, stream=True, timeout=30)
    img_response.raise_for_status()
    written = 0
    try:
        with open(part_path, "wb") as file_handle:
            for chunk in img_response.iter_content(chunk_size=8192):
                if not chunk:
                    continue
                written += len(chunk)
                if written > MAX_ARTWORK_BYTES:
                    raise ValueError("The artwork is larger than this app accepts")
                file_handle.write(chunk)
        os.replace(part_path, save_path)
    except Exception:
        # A partial file is worse than none: the gallery would list something that
        # no viewer can open, and the TV would refuse it.
        with contextlib.suppress(OSError):
            os.remove(part_path)
        raise

    return filename

if __name__ == "__main__":
    url_input = input("Enter Reframed URL:\n> ")
    if url_input.strip():
        get_image_from_reframed_gallery(url_input)