# AGENTS.md

The shared rules for every Raaqim project. Each standard is a folder with its rules, a template, and a check.

## Layout

- `readme/standard.md`: the README rules.
- `readme/template.md`: the README standard as a file to copy. The check reads the shared text from it: the header form and the ending.
- `readme/check.py`: checks a repository's README, links, and `NOTICE`. Python standard library only.
- `readme/audit.sh`: clones every repository in the organization with `gh`, and runs the check on each.
- `readme/test_check.py`: the tests. They also run the check on this repository's own README.

## Rules

- This README follows the README standard. Run `python3 -m unittest discover readme` after every change.
- Change a rule in `standard.md`, `template.md`, and `check.py` together, so the three agree.
- A rule names no private repository, address, bucket, or server, and no person's email address.
- A closing hadith is from Sahih al-Bukhari or Sahih Muslim. Find its exact words at its sunnah.com number in one source, and in the same book in a second, independent source, before it goes in.
- Write by the "Writing" rules in `readme/standard.md`: short sentences, the active voice, commands for instructions, and one word for one meaning.
- Commits: use a GitHub no-reply address as the author. Add no `Co-authored-by:` trailer.
