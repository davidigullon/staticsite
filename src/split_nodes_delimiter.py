from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for node in old_nodes:
        if node.text_type == TextType.TEXT:
            split_text = node.text.split(delimiter)
            if len(split_text) % 2 == 0:
                raise Exception("Missing delimiter")
            for index, text in enumerate(split_text):
                if text == "":
                    continue
                if index % 2 == 0:
                    new_node = TextNode(text, TextType.TEXT)
                    new_nodes.append(new_node)
                else:
                    new_node = TextNode(text, text_type)
                    new_nodes.append(new_node)
        else:
            new_nodes.append(node)
    return new_nodes


