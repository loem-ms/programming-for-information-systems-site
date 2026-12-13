"""Check the course website before and after the MyST build.

    python scripts/validate.py .                                     # before the build
    python scripts/validate.py . --html _build/html --log myst-build.log   # after the build

Before the build it checks that every page in myst.yml exists, every link and Colab
button points to a real file, every embedded animation ({iframe}) and every link to this
site's own assets is a real file, no instructor material is published, the kit ZIP passes
its own tests, and every student notebook (English and Khmer) runs from top to bottom
with this Python.
After the build it checks the generated pages, the static downloads and the build log.
This file is generated from tools/site_validate.py in the authoring workspace.
"""
import argparse
import builtins
import contextlib
import importlib
import io
import json
import linecache
import os
import re
import subprocess
import sys
import tempfile
import zipfile
from html.parser import HTMLParser
from pathlib import Path

PUBLIC_REPO = "loem-ms/programming-for-information-systems-site"
FORM = "https://docs.google.com/forms/d/e/1FAIpQLSdM6P3ZrTaTwMAEcwZNa6-4Wl-ebus3ClRLIZinsTr4kXOBaA/viewform"
COLAB = "https://colab.research.google.com/github/" + PUBLIC_REPO + "/blob/main/content/"
SITE_URL = "https://loem-ms.github.io/programming-for-information-systems-site/"
SITE_ROOT = SITE_URL.rstrip("/")
SITE_ASSETS = SITE_URL + "assets/"
STATIC_PREFIXES = ("slides/", "downloads/", "assets/", "wip/", "exam/")
UI_LIBRARIES = ("gradio", "streamlit")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,}|:{3,})(.*)$")      # CommonMark: at most 3 spaces of indentation
ANIM_SRC = re.compile(re.escape(SITE_ASSETS) + r"anim/(?:km/)?[A-Za-z0-9_]+\.html")
ANIM_PAGE = re.compile(r"(?:km/)?[A-Za-z0-9_]+\.html")
INLINE_CODE = re.compile(r"(?<![`\\])(`+)(?!`)((?:(?!\n[ \t]*\n).)+?)(?<!`)\1(?!`)", re.S)  # equal runs, one paragraph
CSS_REFERENCE = re.compile(r"""url\(\s*['"]?([^'")]*)['"]?\s*\)|@import\s+['"]([^'"]+)['"]""", re.I)
PRIVATE = re.compile(r"programming-for-information-systems(?!-site)")
INSTRUCTOR = re.compile(r"INSTRUCTOR MODEL ANSWER|instructor-only|```\{solution\}|Model answer\.")
LINK = re.compile(r"\]\(([^)\s]+)\)")
REMOTE_PICTURE = re.compile(r"!\[[^\]]*\]\((https?://[^)\s]+)\)")
problems = []


def require(condition, message):
    if not condition:
        problems.append(message)


def toc_files(nodes):
    for node in nodes:
        if "file" in node:
            yield node["file"]
        yield from toc_files(node.get("children", []))


def page_slug(page):
    return re.sub(r"[_\s]+", "-", Path(page).with_suffix("").as_posix().lower())


def site_page_slugs(pages):
    return {""} | {page_slug(page) for page in pages[1:]} if pages else set()


def markdown_of(path):
    if path.suffix == ".md":
        return path.read_text()
    notebook = json.loads(path.read_text())
    return "\n".join("".join(c["source"]) for c in notebook["cells"] if c["cell_type"] == "markdown")


def _closes(opening, found):
    return found.group(1)[0] == opening[0] and len(found.group(1)) >= len(opening) and not found.group(2).strip()


def _lines(text):
    """Yield (kind, line) for Markdown as MyST reads it: kind is "code" inside a code block (a fence without a
    {directive}, fence lines included), "directive" for the opening line of a directive, "fence" for its closing
    line, else "text". Directive bodies are text: they can hold links and nested directives."""
    directives, code = [], None
    for line in text.splitlines():
        found = FENCE.match(line)
        if found and found.group(1)[0] == "`" and "`" in found.group(2):
            found = None                      # CommonMark: a backtick fence's info string has no backtick
        if code:
            if found and _closes(code, found):
                code = None
            yield "code", line
            continue
        if not found:
            yield "text", line
        elif directives and _closes(directives[-1], found):
            directives.pop()
            yield "fence", line
        elif found.group(2).strip().startswith("{"):
            directives.append(found.group(1))
            yield "directive", line
        else:
            code = found.group(1)
            yield "code", line


def iframe_sources(text):
    """The src of every {iframe} directive MyST would render (not the ones shown inside code blocks)."""
    sources = []
    for kind, line in _lines(text):
        info = FENCE.match(line).group(2).strip() if kind == "directive" else ""
        if re.match(r"\{iframe\}", info):
            sources.append(info[len("{iframe}"):].strip())
    return sources


def prose(text):
    """The Markdown without code blocks and `inline code`, so an example such as `![x](drawing.jpg)` is not taken
    for a link."""
    return INLINE_CODE.sub("", "\n".join(line for kind, line in _lines(text) if kind == "text"))


def check_anim_link(content, path, url, kind):
    """An embedded or linked animation page: exactly assets/anim/(km/)<name>.html, the notebook's own edition,
    and the file is published."""
    km_notebook = "km" in path.relative_to(content).parts
    if not ANIM_SRC.fullmatch(url):
        require(False, kind + " that is not a course animation page in " + path.name + ": " + url)
    elif url[len(SITE_ASSETS):].startswith("anim/km/") != km_notebook:
        require(False, kind + " in the other language in " + str(path.relative_to(content)) + ": " + url)
    else:
        require((content / "assets" / url[len(SITE_ASSETS):]).is_file(),
                kind + " is missing in " + path.name + ": " + url)


def check_site_link(content, path, target, page_slugs):
    if target.startswith(SITE_ASSETS + "anim/"):
        check_anim_link(content, path, target, "Link to an animation")
        return
    if target.startswith(SITE_ASSETS):
        rest = target[len(SITE_ASSETS):].split("?")[0]
        if "%" in rest or any(part in ("", ".", "..") for part in rest.split("/")):
            require(False, "Link to a site asset with an unusual path in " + path.name + ": " + target)
        else:
            require((content / "assets" / rest).is_file(),
                    "Link to a missing site asset in " + path.name + ": " + target)
        return
    rest = (target[len(SITE_URL):] if target.startswith(SITE_URL) else "").split("?")[0]
    if rest.startswith(STATIC_PREFIXES):
        if "%" in rest or any(part in ("", ".", "..") for part in rest.split("/")):
            require(False, "Link to a site file with an unusual path in " + path.name + ": " + target)
        else:
            require((content / rest).is_file(), "Link to a missing site file in " + path.name + ": " + target)
        return
    if page_slugs is not None:
        slug = rest[:-1] if rest.endswith("/") else rest
        require(slug in page_slugs, "Link to a missing site page in " + path.name + ": " + target)


def check_links(content, path, page_slugs=None):
    content_root = content.resolve()
    if page_slugs is None and (content_root.parent / "myst.yml").is_file():
        book = json.loads((content_root.parent / "myst.yml").read_text())
        page_slugs = site_page_slugs(list(toc_files(book["project"]["toc"])))
    text = markdown_of(path)
    for source in iframe_sources(text):           # animations: only pages of this site, and they must exist
        check_anim_link(content, path, source, "Embedded page")
    text = prose(text)                              # links shown as examples in code are not links
    for picture in REMOTE_PICTURE.findall(text):   # MyST downloads these on every build; one failure fails the build
        require(False, "Remote picture in " + path.name + " (use a copy under assets/): " + picture)
    for target in LINK.findall(text):
        target = target.split("#")[0]
        if not target or target.startswith(("mailto:", "#")):
            continue
        if target.startswith("http"):
            require(not PRIVATE.search(target), "Link to the private repository in " + path.name + ": " + target)
            if target == SITE_ROOT or target.startswith((SITE_URL, SITE_ROOT + "?")):
                check_site_link(content, path, target, page_slugs)
            if "docs.google.com/forms" in target:
                require(target == FORM, "Unapproved form link in " + path.name + ": " + target)
            if target.startswith(COLAB):
                require((content / target[len(COLAB):]).is_file(), "Colab button to a missing file: " + target)
            continue
        if target.startswith("/"):
            rest = target[1:]
            if "%" in rest or not rest.startswith(STATIC_PREFIXES) or any(part in ("", ".", "..") for part in rest.split("/")):
                require(False, "Broken static link in " + path.name + ": " + target)
            else:
                require((content / rest).is_file(), "Broken static link in " + path.name + ": " + target)
        elif target.startswith("data:"):
            continue
        else:
            resolved = (path.parent / target).resolve()
            require(content_root in resolved.parents and resolved.is_file(),
                    "Broken link in " + path.name + ": " + target)


class _Resources(HTMLParser):
    """The files an HTML page loads: src= on any tag, href= on <link>, url() and @import in <style> and style=.
    Text (for example inside <pre>) is not a reference."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.found, self.in_style = [], False

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key == "src" or (key == "href" and tag == "link"):
                self.found.append(value or "")
            elif key == "style" and value:
                self.found += css_references(value)
        self.in_style = tag == "style"

    def handle_endtag(self, tag):
        self.in_style = False

    def handle_data(self, data):
        if self.in_style:
            self.found += css_references(data)


def css_references(text):
    return [url or imported for url, imported in CSS_REFERENCE.findall(text)]


def anim_page_problems(folder):
    """Problems in a folder of animation pages (build/anim or content/assets/anim): every page exists in both
    editions (<name>.html and km/<name>.html), every file a page or a stylesheet loads exists in the folder,
    and nothing is loaded from the network."""
    folder = Path(folder).resolve()
    found, pages = [], sorted(folder.rglob("*.html"))
    names = {page.relative_to(folder).as_posix() for page in pages}
    for name in sorted(names):
        if not ANIM_PAGE.fullmatch(name):
            found.append("Unexpected animation page (want <name>.html or km/<name>.html): " + name)
        other = name[3:] if name.startswith("km/") else "km/" + name
        if other not in names:
            found.append("Animation page without its other edition: " + name + " (no " + other + ")")
    for path in pages + sorted(folder.rglob("*.css")):
        name, text = path.relative_to(folder).as_posix(), path.read_text(encoding="utf-8", errors="replace")
        if path.suffix == ".css":
            references = css_references(text)
        else:
            parser = _Resources()
            parser.feed(text)
            references = parser.found
        for reference in references:
            reference = reference.strip()
            if reference.startswith(("#", "data:")):
                continue
            if not reference:
                found.append("Animation file has an empty src/href: " + name)
            elif re.match(r"(?i)([a-z][a-z0-9+.-]*:|//)", reference):
                found.append("Animation file loads from the network (or another scheme): " + name + " -> " + reference)
            else:
                target = (path.parent / reference.split("#")[0].split("?")[0]).resolve()
                if folder not in target.parents or not target.is_file():
                    found.append("Animation file uses a missing file: " + name + " -> " + reference)
    return found


def check_notebook(path, colab):
    notebook = json.loads(path.read_text())
    require(notebook.get("nbformat") == 4, "Not an nbformat 4 notebook: " + path.name)
    for cell in notebook["cells"]:
        if cell["cell_type"] == "code":
            require(cell.get("outputs") == [] and cell.get("execution_count") is None,
                    "Notebook has outputs (publish clean notebooks only): " + path.name)
        require(not INSTRUCTOR.search("".join(cell["source"])), "Instructor material in " + path.name)
    has_setup = any("setup" in c.get("metadata", {}).get("tags", []) for c in notebook["cells"])
    if colab and has_setup:
        setup = "".join(next(c for c in notebook["cells"] if "setup" in c.get("metadata", {}).get("tags", []))["source"])
        require("_prepare_kit()" in setup and "import foodbridge as bridge" in setup,
                "Setup cell does not unpack the kit: " + path.name)
    if not colab:
        require(path.stat().st_size < 400000, "Website notebook embeds the kit (too large): " + path.name)


class _Anything:
    """Stands in for matplotlib when it is not installed (Colab has it): accepts any call and draws nothing."""
    def __init__(self, *args, **kwargs):
        pass

    def __call__(self, *args, **kwargs):
        return _Anything()

    def __getattr__(self, name):
        return _Anything()

    def __iter__(self):
        return iter([_Anything(), _Anything()])

    def __getitem__(self, key):
        return _Anything()


def fake_matplotlib():
    """Let notebooks that draw charts run where matplotlib is missing. Return True when the stand-in is used."""
    try:
        import matplotlib  # noqa: F401
        return False
    except ImportError:
        pass
    import types
    package, pyplot = types.ModuleType("matplotlib"), types.ModuleType("matplotlib.pyplot")
    package.__getattr__ = lambda name: _Anything()
    pyplot.__getattr__ = lambda name: _Anything()
    package.pyplot = pyplot
    sys.modules["matplotlib"], sys.modules["matplotlib.pyplot"] = package, pyplot
    return True


def write_file(source):
    """Do what %%writefile path does in Colab: save the rest of the cell as a file."""
    first, _, body = source.lstrip().partition("\n")
    words = first.split()[1:]
    path = [word for word in words if not word.startswith("-")][0]
    with open(path, "a" if ("-a" in words or "--append" in words) else "w", encoding="utf-8") as file:
        file.write(body)


def _is_ui_module(name):
    return name in UI_LIBRARIES or any(name.startswith(lib + ".") for lib in UI_LIBRARIES)


def _module_file(module):
    return module.__dict__.get("__file__") if hasattr(module, "__dict__") else None


def _module_paths(module):
    paths = module.__dict__.get("__path__") if hasattr(module, "__dict__") else None
    if paths is None or isinstance(paths, (str, bytes)):
        return ()
    return getattr(paths, "_path", paths)


def _inside_run(path, run_folder):
    if not isinstance(path, str) or not path:
        return False
    if not os.path.isabs(path):
        return True
    real = os.path.realpath(path)
    return real == run_folder or real.startswith(run_folder + os.sep)


def run_notebook(path):
    """Run every non-ui code cell in a fresh folder. Return a problem message or None."""
    notebook = json.loads(path.read_text())
    namespace = {"__name__": "__main__"}
    here, original_path = os.getcwd(), list(sys.path)
    original_input = builtins.input
    saved_ui = {name: sys.modules[name] for name in list(sys.modules) if _is_ui_module(name)}
    cached_cells = []
    run_folder = "//none"

    def no_input(prompt=""):
        raise RuntimeError("input() was called while running all cells")

    fake_matplotlib()
    for name in set(UI_LIBRARIES) | set(saved_ui):
        sys.modules[name] = None
    builtins.input = no_input
    try:
        with tempfile.TemporaryDirectory() as folder:
            run_folder = os.path.realpath(folder)
            os.chdir(folder)
            sys.path.insert(0, run_folder)  # Jupyter includes its working directory for import.
            try:
                for number, cell in enumerate(notebook["cells"]):
                    if cell["cell_type"] != "code" or "ui" in cell.get("metadata", {}).get("tags", []):
                        continue                  # a ui cell opens a screen and waits for a person: never run here
                    source = "".join(cell["source"])
                    if not source.strip():
                        continue
                    filename = "<" + path.stem + "-cell-" + str(number) + ">"
                    linecache.cache[filename] = (len(source), None, source.splitlines(True), filename)
                    cached_cells.append(filename)
                    try:
                        sink = io.StringIO()
                        with contextlib.redirect_stdout(sink), contextlib.redirect_stderr(sink):
                            if source.lstrip().startswith("%%writefile"):
                                write_file(source)
                            else:
                                exec(compile(source, filename, "exec"), namespace)
                    except Exception as error:
                        return "cell " + str(number) + ": " + type(error).__name__ + ": " + str(error)
            finally:
                if "bridge" in namespace and hasattr(namespace["bridge"], "stop_web"):
                    try:
                        namespace["bridge"].stop_web()
                    except Exception:
                        pass
                os.chdir(here)
    finally:
        os.chdir(here)
        builtins.input = original_input
        for filename in cached_cells:
            linecache.cache.pop(filename, None)
        to_remove = [
            name for name, module in list(sys.modules.items())
            if name == "foodbridge" or name.startswith("foodbridge.")
            or _inside_run(_module_file(module), run_folder)
            or any(_inside_run(p, run_folder) for p in _module_paths(module))
        ]
        sys.path[:] = original_path
        for name in to_remove:
            sys.modules.pop(name, None)
        for name in [m for m in list(sys.modules) if _is_ui_module(m)]:
            sys.modules.pop(name, None)
        sys.modules.update(saved_ui)
        for entry in [e for e in list(sys.path_importer_cache) if _inside_run(e, run_folder)]:
            del sys.path_importer_cache[entry]
        importlib.invalidate_caches()
    return None


def check_kit_zip(path):
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        for needed in ("foodbridge_kit/foodbridge/__init__.py", "foodbridge_kit/run_tests.py",
                       "foodbridge_kit/run_web.py", "foodbridge_kit/my_settings.py"):
            require(needed in names, "Kit ZIP is missing " + needed)
        require(not any("__pycache__" in n or "saved_data" in n for n in names), "Kit ZIP contains cache or data")
        with tempfile.TemporaryDirectory() as folder:
            archive.extractall(folder)
            result = subprocess.run([sys.executable, "run_tests.py"], cwd=os.path.join(folder, "foodbridge_kit"),
                                    capture_output=True, text=True)
            require(result.returncode == 0, "Kit tests failed:\n" + result.stdout[-1500:] + result.stderr[-1500:])
            last = (result.stdout.strip().splitlines() or ["?"])[-1]
            print("  kit tests: " + last)


def validate(folder, html=None, log=None, run=True):
    folder = folder.resolve()
    content = folder / "content"
    book = json.loads((folder / "myst.yml").read_text())
    require(book["site"]["template"] == "book-theme", "Use the standard MyST book theme")
    pages = list(toc_files(book["project"]["toc"]))
    page_slugs = site_page_slugs(pages)
    for page in pages:
        require((folder / page).is_file(), "Page in myst.yml is missing: " + page)
    for path in sorted(content.rglob("*")):
        if path.suffix in (".md", ".ipynb"):
            check_links(content, path, page_slugs)
            if path.suffix == ".md":
                require(not INSTRUCTOR.search(path.read_text()), "Instructor material in " + path.name)
    site_notebooks, downloads = [], []
    for pages_folder, download_folder in ((content / "notebooks", content / "downloads"),
                                          (content / "km" / "notebooks", content / "downloads" / "km")):
        pages_here, downloads_here = sorted(pages_folder.glob("*.ipynb")), sorted(download_folder.glob("*.ipynb"))
        require([p.name for p in pages_here] == [p.name for p in downloads_here],
                "Each website notebook needs a matching Colab download: " + str(pages_folder.relative_to(content)))
        site_notebooks += pages_here
        downloads += downloads_here
    for path in site_notebooks:
        check_notebook(path, colab=False)
    for path in downloads:
        check_notebook(path, colab=True)
    for leaked in (content / "notebooks" / "Midterm.ipynb", content / "downloads" / "Midterm.ipynb",
                   content / "km" / "notebooks" / "Midterm.ipynb", content / "downloads" / "km" / "Midterm.ipynb"):
        require(not leaked.exists(), "Plaintext Midterm.ipynb leaked into public site: " + str(leaked.relative_to(content)))
    for exam_page in (content / "exam" / "midterm.html", content / "exam" / "km" / "midterm.html"):
        require(exam_page.is_file(), "PIN-locked Midterm page is missing: " + str(exam_page.relative_to(content)))
        if exam_page.is_file():
            body = exam_page.read_text()
            require('"iv":' in body and '"data":' in body, "Midterm page is not encrypted: " + exam_page.name)
            require("most_overdue_id" not in body and not INSTRUCTOR.search(body),
                    "Plaintext Midterm content leaked into " + exam_page.name)
    if (content / "assets" / "anim").is_dir():
        for problem in anim_page_problems(content / "assets" / "anim"):
            require(False, problem)
    check_kit_zip(content / "downloads" / "foodbridge_kit.zip")
    if run and not problems:
        python = sys.version.split()[0]
        for path in downloads:
            problem = run_notebook(path)
            require(problem is None, "Notebook does not run on Python " + python + ": " + str(path.relative_to(content)) +
                    " (" + str(problem) + ")")
            print(("  ✅ " if problem is None else "  ❌ ") + str(path.relative_to(content)) + " runs on Python " + python)
    if html:
        html = html.resolve()
        require((html / "index.html").is_file(), "MyST HTML entry point is missing")
        for page in pages[1:]:
            slug = page_slug(page)
            require((html / slug / "index.html").is_file(), "Missing rendered page: " + slug)
        for static in ("slides", "downloads", "assets", "wip", "exam"):
            for path in (content / static).rglob("*"):
                if path.is_file():
                    relative = path.relative_to(content / static)
                    require((html / static / relative).is_file(),
                            "Static file missing from the build: " + static + "/" + relative.as_posix())
    if log:
        markers = ("⛔", "Duplicate identifier", "No target for internal reference", "Cross reference target was not found")
        issues = [line for line in log.read_text().splitlines() if any(m in line for m in markers)]
        require(not issues, "MyST reported broken content:\n" + "\n".join(issues))
    if problems:
        print("FAIL\n- " + "\n- ".join(problems))
        sys.exit(1)
    print("PASS " + str(len(pages)) + " pages, " + str(len(downloads)) + " notebooks, links, downloads and kit"
          + (", rendered site" if html else ""))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--html", type=Path)
    parser.add_argument("--log", type=Path)
    parser.add_argument("--no-run", action="store_true", help="skip running the notebooks")
    args = parser.parse_args()
    validate(args.folder, args.html, args.log, run=not args.no_run and args.html is None)
