
from textnode import TextNode, TextType


def split_nodes_delimiter(
    old_nodes: list[TextNode],
    delimiter: str,
    text_type: TextType
) -> list[TextNode]:

    new_nodes = []

    for old_node in old_nodes:

        # Only split normal text nodes
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        # Split the text using the delimiter
        sections = old_node.text.split(delimiter)

        # An even number of sections means a delimiter is unmatched
        if len(sections) % 2 == 0:
            raise ValueError("Invalid Markdown: unmatched delimiter")

        for i, section in enumerate(sections):

            # Skip empty sections
            if section == "":
                continue

            # Even indexes are normal text
            if i % 2 == 0:
                new_nodes.append(
                    TextNode(section, TextType.TEXT)
                )

            # Odd indexes are formatted text
            else:
                new_nodes.append(
                    TextNode(section, text_type)
                )

    return new_nodes
