from textnode import TextNode, TextType
from extract_markdown_images_and_links import extract_markdown_images, extract_markdown_links

def split_nodes_image(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type == TextType.TEXT:
            images = extract_markdown_images(node.text)
            if len(images) == 0:
                new_nodes.append(node)
            else:
                alt_text, url = images[0]
                sections = node.text.split(f"![{alt_text}]({url})", 1)
                if sections[0] != "":
                    new_nodes.append(TextNode(sections[0], TextType.TEXT))
                new_nodes.append(TextNode(alt_text, TextType.IMAGE, url))
                if sections[1] != "":
                    remaining_node = TextNode(sections[1], TextType.TEXT)
                    remaining_nodes = split_nodes_image([remaining_node])
                    new_nodes.extend(remaining_nodes)
        else:
           new_nodes.append(node) 
    return new_nodes


def split_nodes_link(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type == TextType.TEXT:
            links = extract_markdown_links(node.text)
            if len(links) == 0:
                new_nodes.append(node)
            else:
                link_text, url = links[0]
                sections = node.text.split(f"[{link_text}]({url})", 1)
                if sections[0] != "":
                    new_nodes.append(TextNode(sections[0], TextType.TEXT))
                new_nodes.append(TextNode(link_text, TextType.LINK, url))
                if sections[1] != "":
                    remaining_node = TextNode(sections[1], TextType.TEXT)
                    remaining_nodes = split_nodes_link([remaining_node])
                    new_nodes.extend(remaining_nodes)
        else:
            new_nodes.append(node)
    return new_nodes