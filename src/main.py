import os
import shutil
import sys
from textnode import TextNode, TextType
from generate_page import generate_page


def main():
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"

    copy_files("static", "docs")

    generate_pages_recursive(
        "content",
        "template.html",
        "docs",
        basepath
    )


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


def generate_pages_recursive(
    dir_path_content,
    template_path,
    dest_dir_path,
    basepath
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
                    dest_path,
                    basepath
                )
        else:
            dest_path = os.path.join(dest_dir_path, filename)

            generate_pages_recursive(
                from_path,
                template_path,
                dest_path,
                basepath
            )


if __name__ == "__main__":
    main()