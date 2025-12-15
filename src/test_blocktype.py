import unittest
from blocktype import BlockType, block_to_block_type

class TestBlockType(unittest.TestCase):
    def test_heading_levels(self):
        for i in range(1, 7):
            block = "#" * i + " Heading"
            self.assertEqual(block_to_block_type(block), BlockType.HEADING)

    def test_invalid_heading_levels(self):
        block = "####### Heading"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_code_block(self):
        block = "```code here```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

    def test_paragraph(self):
        block = "Just a paragraph"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_quote_block(self):
        block = ">quote one\n>quote two"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

    def test_unordered_list(self):
        block = "- item 1\n- item 2\n- item 3"
        self.assertEqual(block_to_block_type(block), BlockType.UNORDERED_LIST)

    def test_ordered_list(self):
        block = "1. first\n2. second\n3. third"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)

    def test_invalid_unordered_list(self):
        block = "- item 1\n-item 2"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_invalid_ordered_list(self):
        block = "1. first\n3. second"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_invalid_quote(self):
        block = ">quote\nnot a quote"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_heading_no_space(self):
        block = "##No space"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_invalid_code(self):
        block = "```code without closing"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)
