# README standard

The rules for the `README.md` at the root of every Raaqim repository. [`template.md`](template.md) is the same standard as a file to copy.

Every Raaqim README has the same parts, in the same order, under the same names. The shared parts are the same text in every repository. Only the project's own content changes.

[`check.py`](check.py) checks a repository against this standard: `python3 readme/check.py <repository folder>`. [`audit.sh`](audit.sh) runs it on every repository in the organization.

## The order

1. Header: title, taglines, badges
2. Intro
3. Proof (stats and screenshots, if the project has them)
4. Notice (one alert, if the project needs one)
5. `## What it does`
6. `## Install` (if people install or deploy it)
7. `## Use it` (if people run it by command or by API)
8. Topic sections
9. `## How it works`
10. `## Limits` (if the project has known limits)
11. `## Develop`
12. Special sections (if the project has a case no other project has)
13. `## Contributing`
14. `## Contact`
15. `## License`
16. Closing hadith

Nothing comes after the closing hadith.

## 1. Header

Every header is these three blocks, in this form:

```html
<h1 align="center">Name <sub dir="rtl">الاسم</sub></h1>

<p align="center" dir="rtl"><b>السطر العربي</b></p>
<p align="center">The English line</p>

<p align="center">
  <a href="https://github.com/raaqimorg/<repo>/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/raaqimorg/<repo>/actions/workflows/ci.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="Code: MIT" src="https://img.shields.io/badge/code-MIT-blue.svg"></a>
</p>
```

- Every project has an English name and an Arabic name, and both taglines.
- The English line is a sentence fragment in sentence case, with no period.
- The repository's GitHub description is a shorter form of the English line: a noun phrase that says what the project is, in sentence case, with no period, in 35 characters or fewer. It names a tool only when the project is built around that tool. For example: "Prayer times from coordinates", "Guided yt-dlp downloader". The check does not read it, because it is not in the repository.
- These two badges, in this order, and no others.
- No banner image, table of contents, button, or Markdown `#` heading.

## 2. Intro

One paragraph:

1. "<Name> is ..." in one or two sentences.
2. For a project that runs at an address: "Use it at [example.org](https://example.org)."
3. For a project that runs in a browser: "It has no accounts, no tracking, and no third-party requests." Keep only the parts that are true, in this order.

## 3. Proof

A stats table with a `<sub>` caption that says where the numbers come from, then screenshots in `<p align="center">`, named `.github/readme_screenshot_<view>.webp`, `width="49%"` for two and `width="32%"` for three. A command-line tool shows one session in a `text` block instead.

## 4. Notice

One GitHub alert, `[!NOTE]` or `[!WARNING]`, for the one thing a reader must know before they use the project.

## 5–11. Body

- `What it does`: a list. Each item is `- **A short claim.** The detail.`
- `Install` and `Develop` start with "You need", then each tool, linked, with its version.
- `Develop` holds one `bash` block: clone, `cd`, install, run, and the gate, with aligned `#` comments.
- Topic sections are what only this project has: `API`, `Data`, `Methods`, `Recipes`. Name them with a noun phrase in sentence case.
- `How it works` explains how the parts fit, and holds one table of the parts: `| Part | Role |`, each part linked.
- `Limits`: a list, each item `- **A short claim.** The detail.`

## 12. Special sections

A project keeps a section that only it needs, in its own words, after `Develop` and before `Contributing`. Examples: a partner project's story of the partner and the collaboration, or why someone should contribute to it.

A special section never replaces a shared part. A shared part never moves to make room for one.

## 13–15. The ending

These three sections are the same text in every repository. Replace only `<Name>`, `<repo>`, and `<gate>`, the repository's one gate command, such as `bun run ci`.

```markdown
## Contributing

Report a problem or suggest a change with the [issue forms](https://github.com/raaqimorg/<repo>/issues/new/choose). To change code:

1. Open an issue.
2. Fork the repo, and branch off `main`.
3. Run `<gate>`.
4. Open a pull request into `main`, with `Closes #<issue>` in its description.

[`CONTRIBUTING.md`](.github/CONTRIBUTING.md) gives the full steps. [`AGENTS.md`](AGENTS.md) gives the layout and the rules, written for AI agents and useful to anyone.

## Contact

[Raaqim](https://raaqim.org) maintains <Name>.

| For                                                             | Use                                                                      |
| --------------------------------------------------------------- | ------------------------------------------------------------------------ |
| A problem or an idea                                            | The [issue forms](https://github.com/raaqimorg/<repo>/issues/new/choose) |
| A security report, kept private ([policy](.github/SECURITY.md)) | **Report a vulnerability** on the repository's Security tab              |
| Anything else                                                   | contact@raaqim.org                                                       |

## License

The code is [MIT](LICENSE). [`NOTICE`](NOTICE) lists any third-party material and its terms. The code of conduct is adapted from the [Contributor Covenant](https://www.contributor-covenant.org) 2.1.
```

### Special terms

When the repository holds material whose terms restrict reuse (all rights reserved, must not be changed, owned by an author), the License section adds a second paragraph after the shared one, with one sentence for each:

```markdown
The purification rates in `data/` are not under the MIT license. They come from the Al-Maqased Center for Economic Consultations, which reserves all rights to its published lists, so ask the center before you reuse them.
```

Terms that do not restrict reuse, such as a font under the SIL Open Font License, belong only in `NOTICE`.

A repository that branches off another branch than `main` names its own branch in steps 2 and 4. A project made with a partner names both in Contact: "[Raaqim](https://raaqim.org) and [Partner](https://partner.example) maintain <Name>."

## 16. Closing hadith

Every README ends with one hadith that fits the project, in this form:

```html
<br>

<p align="center" dir="rtl">قَالَ رَسُولُ اللَّهِ ﷺ: «إِنَّ مِنَ الشِّعْرِ حِكْمَةً»<br><sub>رواه البخاري (٦١٤٥)</sub></p>
```

- Take it from Sahih al-Bukhari or Sahih Muslim only.
- Quote the Prophet's words ﷺ exactly, with the source's diacritics, inside «». Drop only a leading «وَ».
- When the words answer a question, give the question: «سُئِلَ رَسُولُ اللَّهِ ﷺ: <question>؟ فَقَالَ: «<answer>»».
- Give the number as sunnah.com numbers it, in Arabic-Indic digits.
- Before it goes in, find the exact words at that number in one source, and in the same book in a second, independent source.

## NOTICE

Every repository has a `NOTICE` file in this form:

```text
Name
https://example.org

The code is under the MIT license (see LICENSE).

<One paragraph for each font, dataset, text, or image under other terms,
with its source, its terms, and its notice if the terms ask for one.>
```

A repository with no third-party material ends after the MIT line.

## Writing

- Short sentences, one idea each. Active voice, present tense.
- Write an instruction as a command: "Run `bun run ci`."
- One word for one meaning, kept through the README.
- A number is evidence: "317 adhkar", not "many adhkar".
- No em-dashes, exclamation marks, emoji in prose, or "simply", "just", "easy".

## Format

- `##` for a section, `###` for a subsection, in sentence case. No `####`.
- Every code block names its language: `bash`, `console`, `text`, or the file's language.
- Backticks for commands, flags, symbols, paths, and values.
- A repo file links as ``[`path`](path)``.
- `<details>` is `<details>`, `<summary><b>Title</b></summary>`, `<br>`, a blank line, the content, a blank line, `</details>`.
- Tables are padded so their columns line up. Run the repo's formatter.

## What a README never holds

- A secret, token, key, or password, even one that looks real. Write `<your SEND_KEY>`.
- A private address, internal hostname, or the name of a private bucket, repository, or server.
- A person's email address. Use contact@raaqim.org.
- A person's name, except an author or a scholar the project cites.
