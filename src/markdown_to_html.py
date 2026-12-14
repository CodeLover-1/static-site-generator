from block_markdown import markdown_to_blocks, block_to_block_type, BlockType
from inline_markdown import text_to_textnodes
from textnode import text_node_to_html_node, TextNode, TextType
from parentnode import ParentNode
from leafnode import LeafNode

def text_to_children(text):
    text_nodes = text_to_textnodes(text)

    children = []

    for text_node in text_nodes:
        html_node = text_node_to_html_node(text_node)
        children.append(html_node)

    return children


def block_to_html_node(block):
    block_type = block_to_block_type(block)

    if block_type == BlockType.PARAGRAPH:
        text = " ".join(block.split("\n"))
        return ParentNode("p", text_to_children(text))

    elif block_type == BlockType.HEADING:
        heading_level = len(block) - len(block.lstrip("#"))
        heading_text = block[heading_level + 1:]
        return ParentNode(
            f"h{heading_level}",
            text_to_children(heading_text)
        )

    elif block_type == BlockType.CODE:
        code_text = block[4:-3]
        code_node = TextNode(code_text, TextType.CODE)
        html_code_node = text_node_to_html_node(code_node)

        return ParentNode("pre", [html_code_node])

    elif block_type == BlockType.QUOTE:
        quote_lines = []

        for line in block.split("\n"):
            quote_text = line[1:]

            if quote_text.startswith(" "):
                quote_text = quote_text[1:]

            quote_lines.append(quote_text)

        quote_text = " ".join(quote_lines)

        return ParentNode(
            "blockquote",
            text_to_children(quote_text)
        )

    elif block_type == BlockType.UNORDERED_LIST:
        items = []

        for line in block.split("\n"):
            item_text = line[2:]
            items.append(
                ParentNode("li", text_to_children(item_text))
            )

        return ParentNode("ul", items)

    elif block_type == BlockType.ORDERED_LIST:
        items = []

        for line in block.split("\n"):
            item_text = line.split(". ", 1)[1]
            items.append(
                ParentNode("li", text_to_children(item_text))
            )

        return ParentNode("ol", items)

    else:
        raise ValueError(f"Unsupported block type: {block_type}")

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)

    html_nodes = []

    for block in blocks:
        html_node = block_to_html_node(block)
        html_nodes.append(html_node)

    return ParentNode("div", html_nodes)