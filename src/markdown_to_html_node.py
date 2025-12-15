from markdown_to_blocks import markdown_to_blocks
from htmlnode import ParentNode
from blocktype import BlockType, block_to_block_type
from markdown_to_textnode import text_to_textnodes
from textnode import text_node_to_html_node, TextNode, TextType

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    parent = ParentNode("div", [])
    for block in blocks:
        print(f"BLOCK: {repr(block)}")
        block_type = block_to_block_type(block)
        if block_type == BlockType.PARAGRAPH:
            children = text_to_children(block)
            paragraph_node = ParentNode("p", children)
            parent.children.append(paragraph_node)
        elif block_type == BlockType.HEADING:
            level = 0
            for char in block:
                if char == "#":
                    level += 1
                else:
                    break
            text = block[level + 1:]
            children = text_to_children(text)
            heading_node = ParentNode(f"h{level}", children)
            parent.children.append(heading_node)
        elif block_type == BlockType.CODE:
            removed = block[3:-3]
            text_node = TextNode(removed, TextType.TEXT)
            code_leaf = text_node_to_html_node(text_node)
            code_node = ParentNode("code", [code_leaf])
            pre_node = ParentNode("pre", [code_node])
            parent.children.append(pre_node)

        elif block_type == BlockType.QUOTE:
            lines = block.split("\n")
            cleaned_lines = [line[2:] for line in lines]
            text = "\n".join(cleaned_lines)
            children = text_to_children(text)
            quote_node = ParentNode("blockquote", children)
            parent.children.append(quote_node)
        elif block_type == BlockType.UNORDERED_LIST:
            lines = block.split("\n")
            li_nodes = []
            for line in lines:
                text = line[2:]
                children = text_to_children(text)
                li_node = ParentNode("li", children)
                li_nodes.append(li_node)
            ul_node = ParentNode("ul", li_nodes)
            parent.children.append(ul_node)
        elif block_type == BlockType.ORDERED_LIST:
            lines = block.split("\n")
            li_nodes = []
            for line in lines:
                text = line.split(". ", 1)[1]
                children = text_to_children(text)
                li_node = ParentNode("li", children)
                li_nodes.append(li_node)
            ol_node = ParentNode("ol", li_nodes)
            parent.children.append(ol_node)
    return parent

def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    return [text_node_to_html_node(node) for node in text_nodes]
