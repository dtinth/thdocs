"""Sphinx extension: download remote images and convert WebP for LaTeX builder."""

from __future__ import annotations

import hashlib
import urllib.request
from pathlib import Path

from docutils import nodes
from PIL import Image
from sphinx.application import Sphinx
from sphinx.util import logging

logger = logging.getLogger(__name__)


def _is_remote(uri: str) -> bool:
    return uri.startswith(("http://", "https://"))


def _download(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "thdocs/0.1.0"})
    with urllib.request.urlopen(req, timeout=30) as response:
        dest.write_bytes(response.read())


# Raster formats LaTeX (xelatex) can embed directly, keyed by PIL format name.
_LATEX_RASTER_EXT = {"PNG": ".png", "JPEG": ".jpg"}


def _ensure_local_image(uri: str, cache_dir: Path) -> str:
    """Download a remote image and return a local path LaTeX can embed.

    The file type is detected from the downloaded bytes, not the URL, so
    extensionless URLs (e.g. GitHub user-attachments) work. Raster formats
    LaTeX can't embed (WebP, GIF, ...) are converted to PNG.
    """
    url_hash = hashlib.sha256(uri.encode()).hexdigest()[:16]
    raw = cache_dir / f"{url_hash}.download"

    if not raw.exists():
        logger.info("Downloading remote image: %s", uri)
        _download(uri, raw)

    if raw.read_bytes()[:5] == b"%PDF-":
        return str(_copy_once(raw, raw.with_suffix(".pdf")))

    try:
        with Image.open(raw) as im:
            fmt = im.format
            ext = _LATEX_RASTER_EXT.get(fmt or "")
            if ext:
                return str(_copy_once(raw, raw.with_suffix(ext)))
            png_path = raw.with_suffix(".png")
            if not png_path.exists():
                logger.info("Converting %s image to PNG: %s", fmt, uri)
                if im.mode not in ("RGB", "RGBA", "L", "LA"):
                    im = im.convert("RGBA")
                im.save(png_path, "PNG")
            return str(png_path)
    except Image.UnidentifiedImageError:
        # Not a raster image PIL knows (e.g. SVG); fall back to the URL's extension.
        ext = Path(uri.split("?")[0]).suffix.lower() or ".bin"
        return str(_copy_once(raw, raw.with_suffix(ext)))


def _copy_once(src: Path, dest: Path) -> Path:
    if not dest.exists():
        dest.write_bytes(src.read_bytes())
    return dest


def _process_doctree(app: Sphinx, doctree: nodes.document) -> None:
    if app.builder.name != "latex":
        return

    cache_dir = Path(app.outdir).parent / "_remote_images"

    for img in doctree.findall(nodes.image):
        uri = img.get("uri", "")
        if _is_remote(uri):
            try:
                local = _ensure_local_image(uri, cache_dir)
                img["uri"] = local
            except Exception as exc:
                logger.warning("Failed to fetch remote image %s: %s", uri, exc)


def setup(app: Sphinx):
    app.connect("doctree-read", _process_doctree)
    return {
        "version": "0.1.0",
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }
