import unittest

from block_markdown import (
    BlockType,
    markdown_to_blocks,
    block_to_block_type,
)


class TestMarkdownToBlocks(unittest.TestCase):

    def test_markdown_to_blocks(self):
        md = """This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)

        expected = [
            "This is **bolded** paragraph",
            "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
            "- This is a list\n- with items",
        ]

        self.assertEqual(blocks, expected)

    def test_empty_markdown(self):
        self.assertEqual(markdown_to_blocks(""), [])

    def test_multiple_blank_lines(self):
        md = """First paragraph


Second paragraph



Third paragraph"""

        expected = [
            "First paragraph",
            "Second paragraph",
            "Third paragraph",
        ]

        self.assertEqual(markdown_to_blocks(md), expected)

    def test_leading_and_trailing_whitespace(self):
        md = """

First paragraph

Second paragraph

"""

        expected = [
            "First paragraph",
            "Second paragraph",
        ]

        self.assertEqual(markdown_to_blocks(md), expected)

    def test_single_block(self):
        md = "This is a single paragraph."

        self.assertEqual(
            markdown_to_blocks(md),
            ["This is a single paragraph."]
        )

class TestBlockToBlockType(unittest.TestCase):

    def test_heading(self):
        self.assertEqual(
            block_to_block_type("# Hello World"),
            BlockType.HEADING
        )

    def test_heading_levels(self):
        for i in range(1, 7):
            block = "#" * i + " Heading"
            self.assertEqual(
                block_to_block_type(block),
                BlockType.HEADING
            )

    def test_invalid_heading(self):
        self.assertEqual(
            block_to_block_type("####### Too many hashes"),
            BlockType.PARAGRAPH
        )

    def test_code_block(self):
        block = "```\nprint('Hello')\n```"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.CODE
        )

    def test_quote_block(self):
        block = "> First line\n> Second line\n>Third line"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.QUOTE
        )

    def test_invalid_quote(self):
        block = "> First line\nSecond line"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_unordered_list(self):
        block = "- First\n- Second\n- Third"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.UNORDERED_LIST
        )

    def test_invalid_unordered_list(self):
        block = "- First\nSecond"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_ordered_list(self):
        block = "1. First\n2. Second\n3. Third"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.ORDERED_LIST
        )

    def test_ordered_list_must_start_at_one(self):
        block = "2. First\n3. Second"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_ordered_list_must_increment(self):
        block = "1. First\n3. Second"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_paragraph(self):
        block = "This is a normal paragraph."

        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )



if __name__ == "__main__":
    unittest.main()