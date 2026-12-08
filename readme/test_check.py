import os
import shutil
import tempfile
import unittest

import check

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()


def errors(problems):
    return [p for p in problems if not p.startswith("warning:")]


class ThisRepository(unittest.TestCase):
    def test_this_readme_follows_the_standard(self):
        self.assertEqual(errors(check.check_repo(ROOT)), [])

    def test_the_template_follows_the_standard(self):
        template = open(check.TEMPLATE, encoding="utf-8").read()
        self.assertEqual(errors(check.check_text(template)), [])


class Variations(unittest.TestCase):
    def test_a_partner_project_names_both_maintainers(self):
        text = README.replace(
            "[Raaqim](https://raaqim.org) maintains Standards.",
            "[Raaqim](https://raaqim.org) and [Partner](https://partner.example) maintain Standards.",
        )
        self.assertEqual(errors(check.check_text(text)), [])

    def test_a_project_names_its_own_branch(self):
        text = README.replace("branch off `main`.", "branch off the open version branch.").replace(
            "pull request into `main`,", "pull request into that branch,"
        )
        self.assertEqual(errors(check.check_text(text)), [])

    def test_special_terms_follow_the_shared_license_paragraph(self):
        text = README.replace("2.1.\n\n<br>", "2.1.\n\nThe data is not under the MIT license.\n\n<br>")
        self.assertEqual(errors(check.check_text(text)), [])

    def test_a_special_section_goes_before_contributing(self):
        text = README.replace("## Contributing", "## About the partner\n\nText.\n\n## Contributing")
        self.assertEqual(errors(check.check_text(text)), [])


class Problems(unittest.TestCase):
    def assertFinds(self, text, start):
        found = errors(check.check_text(text))
        self.assertTrue(any(p.startswith(start) for p in found), found)

    def test_a_third_badge(self):
        badge = '  <a href="LICENSE">'
        self.assertFinds(README.replace(badge, '  <a href="x"><img alt="x" src="x"></a>\n' + badge), "header")

    def test_no_arabic_name(self):
        self.assertFinds(README.replace(' <sub dir="rtl">معايير</sub>', ""), "header")

    def test_a_changed_ending(self):
        self.assertFinds(README.replace("gives the full steps.", "has the steps."), "ending")

    def test_a_changed_license(self):
        self.assertFinds(README.replace("The code is [MIT](LICENSE).", "MIT."), "ending")

    def test_no_closing_hadith(self):
        self.assertFinds(README[: README.index("\n<br>\n")] + "\n", "closing")

    def test_a_hadith_from_another_book(self):
        self.assertFinds(README.replace("رواه البخاري", "رواه الترمذي"), "closing")

    def test_sections_out_of_order(self):
        text = README.replace("## Use it", "## Tmp").replace("## How it works", "## Use it").replace("## Tmp", "## How it works")
        self.assertFinds(text, "sections")

    def test_a_section_after_license(self):
        self.assertFinds(README.replace("\n<br>\n", "\n## More\n\nText.\n\n<br>\n"), "sections")

    def test_a_fourth_level_heading(self):
        self.assertFinds(README.replace("## Use it\n", "## Use it\n\n#### Deep\n"), "headings")

    def test_a_banner(self):
        self.assertFinds(README.replace("## What it does", '<img src=".github/readme_banner_light.webp">\n\n## What it does'), "header")

    def test_another_email_is_a_warning(self):
        found = check.check_text(README.replace("contact@raaqim.org", "someone@example.org"))
        self.assertIn("warning: an email other than contact@raaqim.org: someone@example.org", found)


class Files(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()
        shutil.copytree(ROOT, self.folder, dirs_exist_ok=True, ignore=shutil.ignore_patterns(".git", "graft", ".claude"))

    def tearDown(self):
        shutil.rmtree(self.folder)

    def test_a_missing_notice(self):
        os.remove(os.path.join(self.folder, "NOTICE"))
        self.assertIn("NOTICE: missing", check.check_repo(self.folder))

    def test_a_broken_link(self):
        os.remove(os.path.join(self.folder, "AGENTS.md"))
        self.assertIn("links: no file AGENTS.md", check.check_repo(self.folder))


if __name__ == "__main__":
    unittest.main()
