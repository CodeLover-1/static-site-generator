from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")

    result = []

    for block in blocks:
        block = block.strip()

        if block:
            result.append(block)

    return result

def block_to_block_type(block):
    lines = block.split("\n")

    # Check heading
    first_line = lines[0]

    if first_line.startswith("#"):
        count = len(first_line) - len(first_line.lstrip("#"))

        if 1 <= count <= 6 and first_line[count:count + 1] == " ":
            return BlockType.HEADING

    # Check code block
    if (
        len(lines) >= 2
        and lines[0] == "```"
        and lines[-1] == "```"
    ):
        return BlockType.CODE

    # Check quote block
    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    # Check unordered list
    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    # Check ordered list
    if all(
        line.startswith(f"{i}. ")
        for i, line in enumerate(lines, start=1)
    ):
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH