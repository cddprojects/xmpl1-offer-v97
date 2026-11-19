from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
CSS = (ROOT / "assets" / "css" / "site.css").read_text(encoding="utf-8")


def custom_property(name):
    match = re.search(rf"--{re.escape(name)}:\s*(#[0-9a-fA-F]{{3,6}});", CSS)
    if not match:
        raise AssertionError(f"Missing --{name} color token")
    return match.group(1)


def relative_luminance(hex_color):
    value = hex_color.removeprefix("#")
    if len(value) == 3:
        value = "".join(channel * 2 for channel in value)
    channels = [int(value[index:index + 2], 16) / 255 for index in (0, 2, 4)]
    linear = [
        channel / 12.92
        if channel <= 0.04045
        else ((channel + 0.055) / 1.055) ** 2.4
        for channel in channels
    ]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast_ratio(foreground, background):
    lighter, darker = sorted(
        (relative_luminance(foreground), relative_luminance(background)),
        reverse=True,
    )
    return (lighter + 0.05) / (darker + 0.05)


def normal_text_pairs():
    muted = custom_property("text-muted-strong")
    clay_text = custom_property("clay-text")
    clay_action = custom_property("clay-action")
    clay_action_hover = custom_property("clay-action-hover")
    clay_on_dark = custom_property("clay-on-dark")
    return {
        "muted text / page ivory": (muted, "#fffdf9"),
        "muted text / hero cream": (muted, "#f5f0e8"),
        "muted text / warm card": (muted, "#f1eee7"),
        "muted text / sage card": (muted, "#e5eee8"),
        "muted text / jobs and FAQ warm background": (muted, "#f4efe7"),
        "muted text / benefits warm background": (muted, "#f3eee6"),
        "muted placeholder / input background": (muted, "#f7f5f0"),
        "clay text / page ivory": (clay_text, "#fffdf9"),
        "clay text / hero cream": (clay_text, "#f5f0e8"),
        "clay text / warm card": (clay_text, "#f1eee7"),
        "clay text / sage card": (clay_text, "#e5eee8"),
        "clay text / label ivory": (clay_text, "#fff9f2"),
        "clay text / pill rose": (clay_text, "#f6ece7"),
        "clay text / FAQ warm background": (clay_text, "#f4efe7"),
        "clay rating / white review card": (clay_text, "#ffffff"),
        "white text / clay action": ("#ffffff", clay_action),
        "white text / clay action hover": ("#ffffff", clay_action_hover),
        "light clay rating / featured navy card": (clay_on_dark, "#243b33"),
    }


class HomepageContrastTests(unittest.TestCase):
    def test_normal_text_pairs_meet_wcag_aa(self):
        for context, (foreground, background) in normal_text_pairs().items():
            with self.subTest(context=context):
                self.assertGreaterEqual(
                    contrast_ratio(foreground, background),
                    4.5,
                    f"{context}: {foreground} on {background}",
                )

    def test_input_border_and_focus_ring_have_non_text_contrast(self):
        for context, color in {
            "input border": custom_property("input-border"),
            "input focus ring": custom_property("focus-ring"),
        }.items():
            with self.subTest(context=context):
                self.assertGreaterEqual(
                    contrast_ratio(color, "#f7f5f0"),
                    3,
                    f"{context}: {color} on #f7f5f0",
                )

    def test_stylesheet_has_no_important_declarations(self):
        self.assertNotIn("!important", CSS)

    def test_compliance_disclosures_are_at_least_twelve_pixels(self):
        for selector in (
            ".hero-note",
            ".pay-label",
            ".fine",
            ".review-result-note",
            ".reviews-note",
            ".legal",
        ):
            match = re.search(
                rf"{re.escape(selector)}\s*\{{(?P<body>.*?)\}}",
                CSS,
                re.DOTALL,
            )
            self.assertIsNotNone(match, f"Missing {selector} rule")
            size = re.search(r"font-size:\s*(\d+)px", match.group("body"))
            self.assertIsNotNone(size, f"Missing font size for {selector}")
            self.assertGreaterEqual(int(size.group(1)), 12, selector)

    def test_native_details_marker_is_hidden(self):
        self.assertRegex(
            CSS,
            r"summary::\-webkit\-details\-marker\s*\{\s*display:\s*none;\s*\}",
        )


if __name__ == "__main__":
    unittest.main()
