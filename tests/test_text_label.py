"""Custom text should preserve explicit line breaks while fitting the label."""
import unittest
from unittest.mock import patch

from PIL import ImageDraw

from printerb_core import b1_label_printer as b1


class TextLayoutTests(unittest.TestCase):
    def test_only_explicit_newlines_split_text(self):
        original = ImageDraw.ImageDraw.text
        for text, expected in (("alarm", ["alarm"]),
                               ("alarm\n提醒", ["alarm", "提醒"]),
                               ("這是一段比較長的標籤文字", ["這是一段比較長的標籤文字"])):
            with self.subTest(text=text), patch.object(
                ImageDraw.ImageDraw, "text", autospec=True, side_effect=original
            ) as draw:
                image = b1.render_text_label(text)
                self.assertEqual([call.args[2] for call in draw.call_args_list], expected)
                bounds = image.convert("L").point(lambda value: 255 - value).getbbox()
                self.assertIsNotNone(bounds)
                self.assertGreaterEqual(bounds[0], 32)
                self.assertGreaterEqual(bounds[1], 8)
                self.assertLessEqual(bounds[2], image.width - 8)
                self.assertLessEqual(bounds[3], image.height - 8)
