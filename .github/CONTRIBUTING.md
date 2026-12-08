# Contributing

## Start with an issue

Every pull request links to an [issue](https://github.com/raaqimorg/standards/issues). For a rule that is wrong or unclear, name the file and the rule. For a new rule, say what differs between projects today, and name them. For a security vulnerability, see [SECURITY.md](SECURITY.md) instead.

Agree on a new rule in the issue before you write it. A rule changes every Raaqim project, so keep each pull request to one rule.

## Making changes

1. Fork the repo and create a branch off `main`.
2. Change the rule in `standard.md`, the template, and the check together, so the three agree. [`AGENTS.md`](../AGENTS.md) describes the layout and the rules.
3. Add a test to `test_check.py` for a new or changed check.
4. Run `python3 -m unittest discover readme`. GitHub Actions runs the same gate on every push and pull request.
5. Open the pull request with `Closes #<issue>` in its description.

## Keeping your email private

Every commit carries an author email, and a push publishes it. To commit only with an address you choose, such as a GitHub no-reply address:

1. Set it for this clone only: `git config --local user.email <address>`.
2. On GitHub, under Settings, then Emails, turn on "Keep my email addresses private" and "Block command line pushes that expose my email".

## License

By contributing, you agree that your contributions are licensed under the project's [MIT license](../LICENSE).
