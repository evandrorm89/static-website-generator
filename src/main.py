import os
import shutil
import sys
from textnode import TextNode, TextType
from website import copy_static, generate_pages_recursive

dir_path_static = "./static"
dir_path_docs = "./docs"


def main():
    print("Deleting docs directory...")
    if os.path.exists(dir_path_docs):
        shutil.rmtree(dir_path_docs)

    print("Copying static files to docs directory")
    copy_static(dir_path_static, dir_path_docs)

    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"
    generate_pages_recursive(
        "./content",
        "./template.html",
        dir_path_docs,
        basepath,
    )


if __name__ == "__main__":
    main()
