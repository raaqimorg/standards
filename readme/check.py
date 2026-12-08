"""Check a repository's README.md against the README standard.

Usage: python3 readme/check.py <repository folder>...

Prints each problem, and exits with 1 if any repository has one.
template.md is the source of the shared text: the header form and the ending.
"""

import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "template.md")

STANDARD_ORDER = ["What it does", "Install", "Use it", "How it works", "Limits", "Develop"]
REQUIRED = ["What it does", "How it works", "Develop", "Contributing", "Contact", "License"]
ENDING = ["Contributing", "Contact", "License"]
ALLOWED_EMAILS = {"contact@raaqim.org"}

HEADER = re.compile(
    r'\A<h1 align="center">(?P<name>[^<]+) <sub dir="rtl">[^<]+</sub></h1>\n\n'
    r'<p align="center" dir="rtl"><b>[^<]+</b></p>\n'
    r'<p align="center">[^\n]+[^.\n]</p>\n\n'
    r'<p align="center">\n'
    r'  <a href="https://github\.com/raaqimorg/(?P<repo>[\w.-]+)/actions/workflows/ci\.yml">'
    r'<img alt="CI" src="https://github\.com/raaqimorg/(?P=repo)/actions/workflows/ci\.yml/badge\.svg"></a>\n'
    r'  <a href="LICENSE"><img alt="Code: MIT" src="https://img\.shields\.io/badge/code-MIT-blue\.svg"></a>\n'
    r"</p>\n"
)

CLOSING = re.compile(
    r'\n<br>\n\n<p align="center" dir="rtl">'
    r"(?:قَالَ رَسُولُ اللَّهِ ﷺ: |سُئِلَ رَسُولُ اللَّهِ ﷺ: [^«\n]+؟ فَقَالَ: )"
    r"«[^«»\n]+»"
    r"<br><sub>رواه (?:البخاري|مسلم) \([٠-٩]+\)</sub></p>\n\Z"
)

MAINTAINERS = re.compile(
    r"^\[Raaqim\]\(https://raaqim\.org\) "
    r"(?:maintains [^\n]+|and \[[^\]]+\]\(https://[^)\s]+\) maintain [^\n]+)\.$",
    re.M,
)


def squeeze(text):
    """Ignore table padding: the formatter pads columns to each table's widths."""
    text = re.sub(r"-{3,}", "---", text)
    return re.sub(r"[ \t]+", " ", text).strip()


def sections(text):
    """The ## sections, as (title, body) pairs, outside code blocks."""
    out, title, start = [], None, 0
    for m in re.finditer(r"^```.*?^```|^## ([^\n]+)$", text, re.M | re.S):
        if m.group(1) is None:
            continue
        if title is not None:
            out.append((title, text[start : m.start()]))
        title, start = m.group(1).strip(), m.end()
    if title is not None:
        out.append((title, text[start:]))
    return out


def slug(heading):
    heading = re.sub(r"<[^>]+>", "", heading).strip().lower()
    heading = re.sub(r"[`*_]", "", heading)
    heading = "".join(
        c for c in heading if c.isalnum() or c in " -" or unicodedata.category(c).startswith("M")
    )
    return heading.replace(" ", "-")


def template_ending(name, repo):
    """The shared ending from template.md, from ## Contributing to the License paragraph."""
    text = open(TEMPLATE, encoding="utf-8").read()
    text = text[text.index("## Contributing") : text.index("\n<br>\n")].strip()
    return text.replace("raaqimorg/name/", f"raaqimorg/{repo}/").replace("maintains Name.", f"maintains {name}.")


def check_text(text):
    """Problems in the README text alone."""
    problems = []
    header = HEADER.match(text)
    if not header:
        problems.append("header: not the standard title, taglines, and two badges (CI, Code: MIT)")
        return problems
    name, repo = header.group("name"), header.group("repo")

    titles = [t for t, _ in sections(text)]
    for t in REQUIRED:
        if t not in titles:
            problems.append(f"sections: no ## {t}")
    if titles[-3:] != ENDING:
        problems.append(f"sections: must end with {', '.join(ENDING)}, not {', '.join(titles[-3:])}")
    known = [t for t in titles if t in STANDARD_ORDER]
    if known != sorted(known, key=STANDARD_ORDER.index):
        problems.append(f"sections: {', '.join(known)} is not the standard order")
    if "How it works" in titles and "Develop" in titles:
        between = titles[titles.index("How it works") + 1 : titles.index("Develop")]
        if [t for t in between if t != "Limits"]:
            problems.append(f"sections: only Limits goes between How it works and Develop, not {', '.join(between)}")
    if re.search(r"^#### ", text, re.M) or re.search(r"^# ", re.sub(r"```.*?```", "", text, flags=re.S), re.M):
        problems.append("headings: use ## and ### only")

    if "## Contributing" in text:
        ending = text[text.index("## Contributing") :]
        got = ending
        step2 = re.search(r"^2\. Fork the repo, and branch off (.+)\.$", got, re.M)
        step4 = re.search(r"^4\. Open a pull request into (.+), with `Closes #<issue>`", got, re.M)
        gate = re.search(r"^3\. Run `([^`]+)`\.$", got, re.M)
        lead = MAINTAINERS.search(got)
        want = template_ending(name, repo)
        if step2:
            want = want.replace("branch off `main`.", f"branch off {step2.group(1)}.")
        if step4:
            want = want.replace("pull request into `main`,", f"pull request into {step4.group(1)},")
        if gate:
            want = want.replace("3. Run `bun run ci`.", f"3. Run `{gate.group(1)}`.")
        if lead:
            want = want.replace(f"[Raaqim](https://raaqim.org) maintains {name}.", lead.group(0))
        else:
            problems.append("contact: the first line must say who maintains the project")
        license_end = got.find("\n", got.index("## License") + len("## License\n\n")) if "## License" in got else -1
        shared = got[:license_end] if license_end != -1 else got
        if squeeze(shared) != squeeze(want):
            problems.append("ending: Contributing, Contact, and License differ from template.md")

    if not CLOSING.search(text):
        problems.append("closing: the README must end with the closing hadith, in the standard form")

    for email in set(re.findall(r"[\w.%+-]+@[\w-]+(?:\.[\w-]+)+", text)):
        if email not in ALLOWED_EMAILS and not email.endswith("users.noreply.github.com"):
            problems.append(f"warning: an email other than contact@raaqim.org: {email}")
    if "readme_banner" in text:
        problems.append("header: a banner image")
    return problems


def check_repo(folder):
    """Problems in the README, its links, and the NOTICE file of one repository."""
    path = os.path.join(folder, "README.md")
    if not os.path.exists(path):
        return ["README.md: missing"]
    text = open(path, encoding="utf-8").read()
    problems = check_text(text)

    body = re.sub(r"```.*?```", "", text, flags=re.S)
    anchors = {slug(h) for h in re.findall(r"(?m)^#{1,6} (.+)$", body)}
    targets = re.findall(r"\]\(([^)\s]+)\)", body) + re.findall(r'(?:href|src|srcset)="([^"]+)"', body)
    for target in sorted(set(targets)):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        if target.startswith("#"):
            if target[1:] not in anchors:
                problems.append(f"links: no heading for {target}")
        elif not os.path.exists(os.path.join(folder, target.split("#")[0])):
            problems.append(f"links: no file {target}")

    notice = os.path.join(folder, "NOTICE")
    if not os.path.exists(notice):
        problems.append("NOTICE: missing")
    elif "The code is under the MIT license (see LICENSE)." not in open(notice, encoding="utf-8").read():
        problems.append("NOTICE: no MIT line")
    return problems


def main(folders):
    failed = False
    for folder in folders:
        problems = check_repo(folder)
        errors = [p for p in problems if not p.startswith("warning:")]
        failed = failed or bool(errors)
        label = os.path.basename(os.path.abspath(folder))
        print(f"{label}: {'ok' if not errors else 'FAIL'}")
        for p in problems:
            print(f"  {p}")
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__.strip())
    sys.exit(main(sys.argv[1:]))
