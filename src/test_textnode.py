import unittest

from textnode import TextNode, TextType
from split_nodes_delimiter import split_nodes_delimiter
from extract_markdown_images_and_links import extract_markdown_images, extract_markdown_links
from split_nodes_images_and_links import split_nodes_image, split_nodes_link
from markdown_to_textnode import text_to_textnodes
from markdown_to_blocks import markdown_to_blocks


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_eq_different_text(self):
        node = TextNode("text1", TextType.BOLD)
        node2 = TextNode("text2", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_eq_different_text_type(self):
        node = TextNode("text", TextType.BOLD)
        node2 = TextNode("text", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_url_is_none(self):
        node = TextNode("text", TextType.BOLD)
        node2 = TextNode("text", TextType.BOLD, "https://www.google.com")
        self.assertNotEqual(node, node2)

    def test_split_nodes_delimiter_code(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        result = split_nodes_delimiter([node], "`", TextType.CODE)
        expected = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word", TextType.TEXT)
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_delimiter_bold(self):
        node = TextNode("This is text with a **bold** word", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        expected = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" word", TextType.TEXT)
        ]
        self.assertEqual(result, expected)

    def test_split_nodes_delimiter_multiple(self):
        node = TextNode("This is text with one **bold** word and another **bold** word", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        expected = [
            TextNode("This is text with one ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" word and another ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" word", TextType.TEXT)

        ]
        self.assertEqual(result, expected)\
        
    def test_split_nodes_delimiter_non_text_node(self):
        node = TextNode("already bold", TextType.BOLD)
        result = split_nodes_delimiter([node], "`", TextType.CODE)
        expected = [TextNode("already bold", TextType.BOLD)]
        self.assertEqual(result, expected)

    def test_split_node_delimiter_unmatched(self):
        node = TextNode("text with unmatched `delimiter", TextType.TEXT)
        with self.assertRaises(Exception):
            split_nodes_delimiter([node], "`", TextType.CODE)

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com)"

        )
        self.assertListEqual([("to boot dev", "https://www.boot.dev"), ("to youtube", "https://www.youtube.com")], matches)

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )
    
    def test_split_links(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode("to youtube", TextType.LINK, "https://www.youtube.com")
            ],
            new_nodes,
        )

    def test_split_image_non_text_node(self):
        node = TextNode("I am bold", TextType.BOLD)
        result = split_nodes_image([node])
        expected = [TextNode("I am bold", TextType.BOLD)]
        self.assertEqual(result, expected)

    def test_split_image_no_images(self):
        node = TextNode("Just plain text with no images", TextType.TEXT)
        result = split_nodes_image([node])
        expected = [TextNode("Just plain text with no images", TextType.TEXT)]
        self.assertEqual(result, expected)

    def test_split_image_at_start(self):
        node = TextNode("![image](https://url.com) followed by text", TextType.TEXT)
        result = split_nodes_image([node])
        expected = [
            TextNode("image", TextType.IMAGE, "https://url.com"),
            TextNode(" followed by text", TextType.TEXT)
        ]
        self.assertListEqual(result, expected)
            
    def test_split_image_no_links(self):
        node = TextNode("Just plain text with no links", TextType.TEXT)
        result = split_nodes_link([node])
        expected = [TextNode("Just plain text with no links", TextType.TEXT)]
        self.assertEqual(result, expected)

    def test_text_to_textnodes(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4VK.jpeg) and a [link](https://boot.dev)"
        result = text_to_textnodes(text)
        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4VK.jpeg"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev")
        ]
        self.assertListEqual(result, expected)

    def test_text_to_textnodes_plain_text(self):
        text = "Just plain text with no markdown"
        result = text_to_textnodes(text)
        expected = [TextNode("Just plain text with no markdown", TextType.TEXT)]
        self.assertListEqual(result, expected)

    def test_text_to_textnodes_bold_only(self):
        text = "This has **bold** text"
        result = text_to_textnodes(text)
        expected = [
            TextNode("This has ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" text", TextType.TEXT)
        ]
        self.assertListEqual(result, expected)

    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- With items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- With items",
            ],
        )

    def test_markdown_to_blocks_excessive_newlines(self):
        md = "Block 1\n\n\n\nBlock 2"
        blocks = markdown_to_blocks(md)
        expected = ["Block 1", "Block 2"]
        self.assertEqual(blocks, expected)

    def test_markdown_to_blocks_with_whitespace(self):
        md = " Block 1 \n\n Block 2 "
        blocks = markdown_to_blocks(md)
        expected = ["Block 1", "Block 2"]
        self.assertEqual(blocks, expected)



    

    

    


if __name__ == "__main__":
    unittest.main()