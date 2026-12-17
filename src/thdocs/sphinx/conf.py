import json
import os
import tomllib
from pathlib import Path

_project_root = Path(os.environ["THDOCS_PROJECT"])
_cfg = tomllib.loads((_project_root / "thdocs.toml").read_text(encoding="utf-8"))

project = _cfg["site"]["title"]
author = _cfg["site"].get("author", "")

# -- Version ---------------------------------------------------------------

release = _cfg["site"].get("version", "")
if not release and (_project_root / "package.json").exists():
    release = "package.json"

if release.endswith(".json"):
    json_path = _project_root / release
    release = json.loads(json_path.read_text(encoding="utf-8")).get("version", "")

# -- Copyright -------------------------------------------------------------

if author:
    copyright = f"%Y, {author}"
else:
    copyright = "%Y"

# ---------------------------------------------------------------------------

extensions = ["myst_parser", "thdocs.sphinx.toctree_json"]
if _cfg["site"].get("genindex"):
    extensions.append("thdocs.sphinx.index_json")
myst_enable_extensions = ["colon_fence", "deflist"]
myst_heading_anchors = 3
master_doc = "index"
exclude_patterns = ["_build", *_cfg["site"].get("exclude", [])]
html_theme = "thdocs"
pygments_style = "one-dark"

if os.environ.get("THDOCS_PDF_BUILD"):
    pygments_style = "default"
    extensions.append("thdocs.sphinx.remote_images")
    latex_show_urls = "footnote"
    latex_show_pagerefs = True

_theme_dir = (Path(__file__).parent.parent / "theme").resolve()
html_theme_path = [str(_theme_dir)]

_static_dir = (Path(__file__).parent.parent / "static").resolve()
html_static_path = [str(_static_dir)]
html_css_files = ["thdocs.css"]
html_js_files = ["thdocs.js"]

html_sidebars = {"**": ["thdocs-sidebar.html"]}

html_context = {}

_pdf_url = os.environ.get("THDOCS_PDF")
if _pdf_url:
    html_context["pdf_url"] = _pdf_url

if _cfg["site"].get("genindex"):
    html_context["genindex"] = True


# -- Review widget (https://github.com/dtinth/docs-review) -------------------


def _github_build() -> tuple[str, str]:
    """(context, commit) of a GitHub Actions build, e.g. ("pr-8", head sha)."""
    if os.environ.get("GITHUB_ACTIONS") != "true":
        return "", ""
    ref = os.environ.get("GITHUB_REF", "")
    commit = os.environ.get("GITHUB_SHA", "")
    if ref.startswith("refs/pull/"):
        event_path = os.environ.get("GITHUB_EVENT_PATH")
        if event_path and Path(event_path).exists():
            pr = json.loads(Path(event_path).read_text(encoding="utf-8")).get("pull_request") or {}
            commit = (pr.get("head") or {}).get("sha") or commit
        return f"pr-{ref.split('/')[2]}", commit
    return "prod", commit


# On by default for PR previews, as project "owner/repo"; [review] adjusts it.
_review = _cfg.get("review", {})
_review_context, _review_commit = _github_build()
_review_project = _review.get("project") or os.environ.get("GITHUB_REPOSITORY", "")
if (
    _review_project
    and _review.get("enabled", True)
    and not os.environ.get("THDOCS_PDF_BUILD")
    and (not _review.get("previews_only", True) or _review_context.startswith("pr-"))
):
    html_context["review"] = {
        "project": _review_project,
        "api": _review.get("api", "https://docs-review.dt.in.th"),
        "script": _review.get("script", "https://dtinth.github.io/docs-review/review.js"),
        "context": _review_context,
        "commit": _review_commit,
    }

# -- LaTeX / PDF output --------------------------------------------------

latex_engine = "xelatex"
latex_use_xindy = False

if os.environ.get("THDOCS_PDF_BUILD"):
    _fonts_dir = (Path(__file__).parent.parent / "fonts").resolve()
    _fp = str(_fonts_dir) + "/"
    latex_elements = {
        "fontpkg": fr"""
\usepackage{{fontspec}}
\usepackage{{ucharclasses}}
\XeTeXlinebreaklocale "th"
\setmainfont[
  Path = {_fp},
  BoldFont = Sarabun-Bold.ttf,
  ItalicFont = Sarabun-Italic.ttf,
  BoldItalicFont = Sarabun-BoldItalic.ttf,
]{{Sarabun-Regular.ttf}}
\setsansfont[
  Path = {_fp},
  BoldFont = Sarabun-Bold.ttf,
  ItalicFont = Sarabun-Italic.ttf,
  BoldItalicFont = Sarabun-BoldItalic.ttf,
]{{Sarabun-Regular.ttf}}
\setmonofont[
  Path = {_fp},
  BoldFont = ComicMono-Bold.ttf,
]{{ComicMono.ttf}}
\newfontfamily{{\emojifont}}[Path = {_fp}]{{NotoEmoji-Regular.ttf}}
\setTransitionsFor{{Dingbats}}{{\emojifont}}{{\normalfont}}
""",
        "preamble": r"""
\setcounter{tocdepth}{4}
\XeTeXuseglyphmetrics=0
""",
    }
else:
    latex_elements = {}
latex_documents = [
    (master_doc, "index.tex", project, author, "howto", False),
]
