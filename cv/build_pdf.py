"""Build the download with Python 3, FFmpeg and TeX Live (komacv).

Run python cv/build_pdf.py before rendering cv/cv.qmd whenever the website
CV or publications change. Only the finished PDF is copied to the website.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import urljoin

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "publications"))
from constructor import TYPES, format_date, publication_order


def tex(text):
    """Quote ordinary text, including URL fragments and percent escapes."""
    escapes = {c: "\\" + c for c in "#%_&{}$"}
    escapes.update({"~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
                    "\\": r"\textbackslash{}", "·": ","})
    return "".join(escapes.get(c, c) for c in text)


def href(url, label):
    url = urljoin("https://marian-klose.com/cv/", url.replace("/index.qmd", "/").replace(".qmd", ".html"))
    return rf"\href{{{tex(url)}}}{{{tex(label)}}}"


def inline(text):
    """Inline styles used in the CV's Quarto definition lists."""
    text = re.sub(r"\[([^\]]+)\]\{\.cv-note\}", r"*\1*", text)
    parts = re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*|\[[^\]]+\]\([^)]+\))", text)
    result = []
    for part in parts:
        if part.startswith("**"):
            result.append(r"\textbf{\color{ink}" + tex(part[2:-2]) + "}")
        elif part.startswith("*"):
            result.append(r"\emph{" + tex(part[1:-1]) + "}")
        elif part.startswith("["):
            label, url = part[1:-1].split("](", 1)
            result.append(href(url, label))
        else:
            result.append(tex(part))
    return "".join(result)


def experience(source):
    sections = re.split(r"^## (.+?) \{#([\w-]+)\}$", source, flags=re.M)
    if len(sections) == 1:
        raise ValueError("No CV sections found")
    # Keep the employment history together, then open the second page with the award.
    ordered = list(zip(sections[1::3], sections[2::3], sections[3::3]))
    ordered.sort(key=lambda s: {"research": 0, "experience": 1, "award": 2}.get(s[1], 3))
    for title, anchor, content in ordered:
        if anchor == "award":
            yield r"\clearpage"
        yield rf"\section{{{tex(title)}}}"
        for entry in re.split(r"\n\n+", content.strip()):
            date, body = entry.split("\n:   ", 1)
            lines = [inline(s.strip()) for s in body.split("\\\n")]
            detail = lines[0]
            if len(lines) > 1:
                detail += r"\newline\small " + r"\newline ".join(lines[1:])
            yield rf"\cvitem{{{tex(date)}}}{{\raggedright {detail}}}"


def publication(p):
    label = TYPES[p["type"]][0]
    lines = [r"\textbf{\color{ink}" + tex(p["title"]) + "}"]
    if p.get("authors"):
        lines.append(tex(p["authors"]).replace("Klose M", r"\textbf{Klose M}"))
    if p.get("description"):
        lines.append(tex(p["description"]))
    info = []
    if p.get("status"):
        info.append(r"\textbf{\color{accent}" + tex(p["status"]) + "}")
    if p.get("venue"):
        info.append(r"\emph{" + tex(p["venue"]) + "}")
    if p.get("ref"):
        info.append(tex(p["ref"]))
    if p.get("online") and p["online"][:4] != p["date"][:4]:
        info.append("Online " + format_date(p["online"]))
    if p.get("note"):
        info.append(tex(p["note"]))
    links = []
    if p.get("doi"):
        links.append(href("https://doi.org/" + p["doi"], p["doi"]))
    if p.get("url"):
        links.append(href(p["url"], p["link_label"]))
    if p.get("preprint"):
        links.append(href("https://doi.org/" + p["preprint"], "arXiv preprint"))
    lines.append(r"\quad ".join(([", ".join(info)] if info else []) +
                                [r"\mbox{" + link + "}" for link in links]))
    body = r"\newline ".join(lines)
    return rf"\record{{{format_date(p['date'])}}}{{{tex(label)}}}{{{body}}}"


def build():
    source = (HERE / "cv.qmd").read_text(encoding="utf-8")
    role = re.search(r"\[(.+?)\]\{\.cv-role\}", source)[1]
    summary = re.search(r"::: \{\.cv-summary\}\n(.*?)\n:::", source, re.S)[1]
    records = json.loads((ROOT / "publications/publications.json").read_text(encoding="utf-8"))
    # The award is already featured in the main CV.
    publications = [publication(p) for p in sorted(records, key=publication_order, reverse=True)
                    if p["type"] != "award" or p["title"] not in source]
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        for name, lines in [("role", [r"\newcommand{\role}{" + tex(role) + "}"]),
                            ("summary", [inline(summary)]), ("experience", experience(source)),
                            ("publications", publications)]:
            (work / f"{name}.tex").write_text("\n".join(lines), encoding="utf-8")
        shutil.copyfile(HERE / "cv.tex", work / "cv.tex")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-i", ROOT / "img/profile.webp",
                        "-frames:v", "1", "portrait.png"], cwd=work, check=True)
        for _ in range(2):
            run = subprocess.run(["pdflatex", "-no-shell-escape", "-interaction=nonstopmode",
                                  "-halt-on-error", "cv.tex"], cwd=work, stdout=subprocess.PIPE)
            if run.returncode:
                raise RuntimeError(run.stdout.decode(errors="replace")[-1500:])
        for line in run.stdout.decode(errors="replace").splitlines():
            if line.startswith(("Overfull", "Output written", "LaTeX Warning")):
                print(line)
        shutil.copyfile(work / "cv.pdf", HERE / "Marian-Klose-CV.pdf")


if __name__ == "__main__":
    build()
