<h1 align="center">Standards <sub dir="rtl">معايير</sub></h1>

<p align="center" dir="rtl"><b>معايير مشاريع راقم</b></p>
<p align="center">The shared rules for every Raaqim project</p>

<p align="center">
  <a href="https://github.com/raaqimorg/standards/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/raaqimorg/standards/actions/workflows/ci.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="Code: MIT" src="https://img.shields.io/badge/code-MIT-blue.svg"></a>
</p>

Standards is the set of rules that every Raaqim project follows. Each standard comes with a template to copy and a check that lists where a project falls short. This README follows the README standard, and the check runs on it in CI.

## What it does

- **One README for every project.** [`readme/standard.md`](readme/standard.md) sets the parts, their order, and the text that every README shares word for word.
- **A template.** [`readme/template.md`](readme/template.md) is the standard as a file to copy.
- **A check.** [`readme/check.py`](readme/check.py) checks a repository's README, its links, and its `NOTICE` file against the standard.
- **An audit.** [`readme/audit.sh`](readme/audit.sh) runs the check on every repository in the organization.

## Use it

To start a README, copy [`readme/template.md`](readme/template.md) to the repository's root, and replace the name, the repository, and the content.

To check one or more repositories:

```bash
python3 readme/check.py ../wirdy ../hya
```

To check every repository in the organization:

```bash
readme/audit.sh
```

The check prints `ok` or `FAIL` for each repository, with one line for each problem, and exits with 1 if any repository fails. An email address other than contact@raaqim.org is a warning, not a failure.

## How it works

Each standard is a folder. The rules are prose, and the template holds the shared text: the check reads the header and the ending from [`readme/template.md`](readme/template.md), so a change to the template is a change to the check. The check ignores table padding, which each repository's formatter sets.

| Part                                           | Role                                                         |
| ---------------------------------------------- | ------------------------------------------------------------ |
| [`readme/standard.md`](readme/standard.md)     | The README rules                                             |
| [`readme/template.md`](readme/template.md)     | The README standard as a file to copy, and the shared text   |
| [`readme/check.py`](readme/check.py)           | Checks a repository against the README standard              |
| [`readme/audit.sh`](readme/audit.sh)           | Clones every repository in the organization, and checks each |
| [`readme/test_check.py`](readme/test_check.py) | The tests for the check                                      |

## Develop

You need [Python](https://www.python.org) 3.11 or later, and the [GitHub CLI](https://cli.github.com) for the audit.

```bash
git clone https://github.com/raaqimorg/standards.git
cd standards
python3 -m unittest discover readme   # the tests, and the check on this README
```

To add a standard, add a folder with its rules, a template, and a check, and list it in [What it does](#what-it-does).

## Contributing

Report a problem or suggest a change with the [issue forms](https://github.com/raaqimorg/standards/issues/new/choose). To change code:

1. Open an issue.
2. Fork the repo, and branch off `main`.
3. Run `python3 -m unittest discover readme`.
4. Open a pull request into `main`, with `Closes #<issue>` in its description.

[`CONTRIBUTING.md`](.github/CONTRIBUTING.md) gives the full steps. [`AGENTS.md`](AGENTS.md) gives the layout and the rules, written for AI agents and useful to anyone.

## Contact

[Raaqim](https://raaqim.org) maintains Standards.

| For                                                             | Use                                                                         |
| --------------------------------------------------------------- | --------------------------------------------------------------------------- |
| A problem or an idea                                            | The [issue forms](https://github.com/raaqimorg/standards/issues/new/choose) |
| A security report, kept private ([policy](.github/SECURITY.md)) | **Report a vulnerability** on the repository's Security tab                 |
| Anything else                                                   | contact@raaqim.org                                                          |

## License

The code is [MIT](LICENSE). [`NOTICE`](NOTICE) lists any third-party material and its terms. The code of conduct is adapted from the [Contributor Covenant](https://www.contributor-covenant.org) 2.1.

<br>

<p align="center" dir="rtl">قَالَ رَسُولُ اللَّهِ ﷺ: «سَدِّدُوا وَقَارِبُوا»<br><sub>رواه البخاري (٦٤٦٤)</sub></p>
