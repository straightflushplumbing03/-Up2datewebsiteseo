"""The desktop nav must not shrink links inside words.

The header is brand + seven links + phone + CTA inside the 1180px wrap. The
natural width is about 1165px, so flex shrink broke links ("Servic/es") and
wrapped the phone to four lines on subpages at 900-1400px (fixed in #248).
Keep the links and phone on one line, and only show the full nav when there is
real slack: collapse to the hamburger at <=1220px.
"""

import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CSS = os.path.join(ROOT, "assets", "css", "style.css")


def nav_issues(css_text):
    css = re.sub(r"/\*.*?\*/", "", css_text, flags=re.S)
    issues = []
    if not re.search(r"\.nav-links a\{[^}]*white-space:\s*nowrap", css):
        issues.append(".nav-links a must set white-space:nowrap")
    if not re.search(r"\.nav-phone\{[^}]*white-space:\s*nowrap", css):
        issues.append(".nav-phone must set white-space:nowrap")
    if not re.search(r"@media \(max-width:\s*1220px\)\{[\s\S]*?\.nav-links\{[^}]*position:absolute", css):
        issues.append("nav links must collapse at <=1220px")
    if not re.search(r"\.nav\{[^}]*max-width:var\(--wrap\)", css):
        issues.append(".nav must stay aligned to --wrap")
    return issues


class NavLayoutTest(unittest.TestCase):
    def test_css_keeps_nav_links_on_one_line(self):
        with open(CSS, encoding="utf-8") as fh:
            issues = nav_issues(fh.read())
        self.assertEqual(issues, [], "; ".join(issues))

    def test_detector_catches_the_old_bug(self):
        broken = (
            ".nav{ max-width:1240px; }"
            ".nav-links a{ font-size:0.94rem; }"
            ".nav-phone{ font-weight:600; }"
            "@media (max-width: 880px){ .nav-links{ position:absolute; } }"
        )
        self.assertEqual(len(nav_issues(broken)), 4)


if __name__ == "__main__":
    unittest.main()
