from html.parser import HTMLParser
from pathlib import Path
import re
import struct
import unittest

ROOT = Path(__file__).resolve().parents[1]
PAGES = [
    ROOT / "index.html",
    ROOT / "privacy-policy" / "index.html",
    ROOT / "terms-of-service" / "index.html",
    ROOT / "thank-you" / "index.html",
]
ADDRESS = "al. Jana Pawła II 80/4, 00-175 Warszawa, Polska"
GENERAL_EMAIL = "rekrutacja@zdalnystart.pl"
PRIVACY_EMAIL = "rodo@zdalnystart.pl"


class ReferenceParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.references = []
        self.start_tags = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        self.start_tags.append((tag, values))
        for attribute in ("href", "src"):
            value = values.get(attribute)
            if value:
                self.references.append(value)


def jpeg_dimensions(path):
    with path.open("rb") as image:
        if image.read(2) != b"\xff\xd8":
            raise AssertionError(f"{path} is not a JPEG")

        while True:
            marker_start = image.read(1)
            if not marker_start:
                raise AssertionError(f"No JPEG size marker found in {path}")
            if marker_start != b"\xff":
                continue

            marker = image.read(1)
            while marker == b"\xff":
                marker = image.read(1)
            if marker in {bytes([value]) for value in range(0xC0, 0xC4)} | {
                bytes([value]) for value in range(0xC5, 0xC8)
            } | {bytes([value]) for value in range(0xC9, 0xCC)} | {
                bytes([value]) for value in range(0xCD, 0xD0)
            }:
                image.read(3)
                height, width = struct.unpack(">HH", image.read(4))
                return width, height

            length_bytes = image.read(2)
            if len(length_bytes) != 2:
                raise AssertionError(f"Malformed JPEG segment in {path}")
            segment_length = struct.unpack(">H", length_bytes)[0]
            image.seek(segment_length - 2, 1)


class SiteContractTests(unittest.TestCase):
    def test_only_four_required_public_pages_exist(self):
        self.assertEqual(len(PAGES), 4)
        for page in PAGES:
            self.assertTrue(page.is_file(), page)
        self.assertFalse((ROOT / "contact").exists())

    def test_pages_are_polish_and_have_titles(self):
        for page in PAGES:
            html = page.read_text(encoding="utf-8")
            self.assertIn('<html lang="pl">', html)
            self.assertRegex(html, r"<title>.+</title>")

    def test_no_preview_file_urls(self):
        for page in PAGES:
            html = page.read_text(encoding="utf-8")
            self.assertNotIn("/files/", html)
            self.assertNotIn("trycloudflare.com", html)

    def test_local_references_exist(self):
        for page in PAGES:
            parser = ReferenceParser()
            parser.feed(page.read_text(encoding="utf-8"))
            for reference in parser.references:
                if reference.startswith(("#", "http:", "https:", "mailto:", "tel:")):
                    continue
                target = (page.parent / reference.split("#", 1)[0]).resolve()
                if reference.endswith("/"):
                    target = target / "index.html"
                self.assertTrue(target.exists(), f"{page}: {reference}")

    def test_homepage_has_application_and_testimonials(self):
        html = PAGES[0].read_text(encoding="utf-8")
        self.assertIn('id="formularz"', html)
        self.assertEqual(html.count('class="review"'), 6)
        self.assertEqual(html.count('class="review featured"'), 1)
        self.assertIn("Wyniki nie są gwarantowane", html)

    def test_application_form_is_disabled_until_secure_configuration_is_verified(self):
        html = PAGES[0].read_text(encoding="utf-8")
        self.assertRegex(
            html,
            r'<button class="btn" type="submit" disabled>',
        )
        self.assertIn("<noscript>", html)
        self.assertNotIn("data-success-url", html)

    def test_images_have_intrinsic_dimensions_and_below_fold_images_are_lazy(self):
        parser = ReferenceParser()
        parser.feed(PAGES[0].read_text(encoding="utf-8"))
        images = [attrs for tag, attrs in parser.start_tags if tag == "img"]
        self.assertEqual(len(images), 5)
        for image in images:
            self.assertRegex(image.get("width", ""), r"^\d+$")
            self.assertRegex(image.get("height", ""), r"^\d+$")
        for image in images:
            if image["src"] != "assets/images/hero-remote-work.jpg":
                self.assertEqual(image.get("loading"), "lazy")

    def test_avatar_jpegs_are_optimized_to_display_size(self):
        for filename in ("avatar-home.jpg", "avatar-cat.jpg", "avatar-bike.jpg"):
            path = ROOT / "assets" / "images" / filename
            with self.subTest(filename=filename):
                self.assertEqual(jpeg_dimensions(path), (128, 128))
                self.assertLess(path.stat().st_size, 50_000)

    def test_accessibility_and_individual_result_disclosures_are_present(self):
        html = PAGES[0].read_text(encoding="utf-8")
        self.assertEqual(
            len(re.findall(r'class="review-stars" role="img" aria-label="Ocena: 5 na 5"', html)),
            7,
        )
        self.assertEqual(
            len(re.findall(r'class="remote-icon" aria-hidden="true"', html)),
            6,
        )
        self.assertEqual(html.count('class="review-result-note"'), 4)
        self.assertIn(
            'alt="Osoba pracująca przy laptopie w domowym miejscu pracy"',
            html,
        )

    def test_thank_you_page_is_not_indexable(self):
        html = (ROOT / "thank-you" / "index.html").read_text(encoding="utf-8")
        self.assertIn('<meta name="robots" content="noindex">', html)

    def test_public_html_has_no_legal_placeholders_or_draft_warnings(self):
        for page in PAGES:
            html = page.read_text(encoding="utf-8")
            self.assertNotIn("[UZUPEŁNIJ:", html)
            self.assertNotIn("legal-warning", html)
            self.assertNotIn('content="Projekt ', html)

    def test_legal_pages_contain_operator_address_and_correct_emails(self):
        privacy = (ROOT / "privacy-policy" / "index.html").read_text(encoding="utf-8")
        terms = (ROOT / "terms-of-service" / "index.html").read_text(encoding="utf-8")

        self.assertIn(ADDRESS, privacy)
        self.assertIn(f'href="mailto:{PRIVACY_EMAIL}"', privacy)
        self.assertIn(ADDRESS, terms)
        self.assertIn(f'href="mailto:{GENERAL_EMAIL}"', terms)

    def test_legal_pages_state_key_user_protections(self):
        privacy = (ROOT / "privacy-policy" / "index.html").read_text(encoding="utf-8")
        terms = (ROOT / "terms-of-service" / "index.html").read_text(encoding="utf-8")

        self.assertIn("Podanie danych jest dobrowolne", privacy)
        self.assertIn("nie dłużej niż 12 miesięcy", privacy)
        self.assertIn("w zależności od tego, co nastąpi wcześniej", privacy)
        self.assertIn("rozdziale V RODO", privacy)
        self.assertIn("wyłącznie na zautomatyzowanym przetwarzaniu", privacy)
        self.assertIn(f'href="mailto:{PRIVACY_EMAIL}"', privacy)
        self.assertIn("14 dni kalendarzowych", terms)

    def test_removed_contact_page_is_not_referenced(self):
        forbidden = "contact" + "/"
        paths = [
            *PAGES,
            ROOT / "README.md",
            ROOT / "assets" / "css" / "site.css",
            ROOT
            / "docs"
            / "superpowers"
            / "specs"
            / "2026-11-17-polish-remote-jobs-landing-design.md",
            ROOT
            / "docs"
            / "superpowers"
            / "plans"
            / "2026-11-18-polish-remote-jobs-site.md",
        ]
        for path in paths:
            with self.subTest(path=path):
                self.assertNotIn(forbidden, path.read_text(encoding="utf-8"))

    def test_no_local_storage(self):
        for path in [ROOT / "index.html", ROOT / "assets" / "js" / "site.js"]:
            if path.exists():
                self.assertNotRegex(
                    path.read_text(encoding="utf-8"),
                    re.compile(r"\b(localStorage|sessionStorage|indexedDB)\b"),
                )

    def test_form_script_has_no_local_success_or_redirect_path(self):
        script = (ROOT / "assets" / "js" / "site.js").read_text(encoding="utf-8")
        self.assertNotRegex(script, r"\b(location|localStorage|sessionStorage|indexedDB)\b")
        self.assertNotIn("thank-you", script)

    def test_plan_documents_the_fail_closed_form_contract(self):
        plan = (
            ROOT
            / "docs"
            / "superpowers"
            / "plans"
            / "2026-11-18-polish-remote-jobs-site.md"
        ).read_text(encoding="utf-8")
        self.assertNotIn("data-success-url", plan)
        self.assertIn('type="submit" disabled', plan)
        self.assertIn("event.preventDefault();", plan)
        self.assertIn('endpoint.protocol === "https:"', plan)
        self.assertIn("form.submit();", plan)

    def test_readme_shows_configuration_before_form_script(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        config = "window.ZDALNYSTART_FORM_CONFIG = {"
        site_script = '<script src="assets/js/site.js" defer></script>'
        self.assertIn(config, readme)
        self.assertIn('endpoint: "https://forms.example.com/applications"', readme)
        self.assertIn(site_script, readme)
        self.assertLess(readme.index(config), readme.index(site_script))
        self.assertIn("qualified Polish counsel", readme)
        self.assertIn("Confirm that `zdalnystart.pl` is controlled", readme)


if __name__ == "__main__":
    unittest.main()
