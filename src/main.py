import os
import shutil
from textnode import TextNode, TextType
from generate_page import generate_page


def main():
    copy_files("static", "public")
    generate_page(
        "content/index.md",
        "template.html",
        "public/index.html"
    )
    node = TextNode(
        "This is some anchor text",
        TextType.LINK,
        "https://www.boot.dev"
    )

    print(node)


def copy_files(source, destination):
    if os.path.exists(destination):
        shutil.rmtree(destination)

    os.makedirs(destination)

    for filename in os.listdir(source):
        source_path = os.path.join(source, filename)
        destination_path = os.path.join(destination, filename)

        if os.path.isfile(source_path):
            print(f"Copying {source_path} to {destination_path}")
            shutil.copy2(source_path, destination_path)

        else:
            copy_files(source_path, destination_path)

if __name__ == "__main__":
    main()