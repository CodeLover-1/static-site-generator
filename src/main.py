import os
import shutil
from textnode import TextNode, TextType
from generate_page import generate_page


def main():
    copy_files("static", "public")
    generate_pages_recursive(
        "content",
        "template.html",
        "public"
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

    os.mkdir(destination)

    for filename in os.listdir(source):
        source_path = os.path.join(source, filename)
        destination_path = os.path.join(destination, filename)

        if os.path.isfile(source_path):
            print(f"Copying {source_path} to {destination_path}")
            shutil.copy2(source_path, destination_path)
        else:
            copy_files(source_path, destination_path)


def generate_pages_recursive(
    dir_path_content,
    template_path,
    dest_dir_path
):
    for filename in os.listdir(dir_path_content):
        from_path = os.path.join(dir_path_content, filename)

        if os.path.isfile(from_path):
            if filename.endswith(".md"):
                dest_filename = filename.replace(".md", ".html")
                dest_path = os.path.join(
                    dest_dir_path,
                    dest_filename
                )

                generate_page(
                    from_path,
                    template_path,
                    dest_path
                )
        else:
            dest_path = os.path.join(dest_dir_path, filename)

            generate_pages_recursive(
                from_path,
                template_path,
                dest_path
            )


if __name__ == "__main__":
    main()