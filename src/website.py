import os
import shutil

from extract_title import extract_title
from markdown_blocks import markdown_to_html_node


def generate_page(
    from_path: str, template_path: str, dest_path: str, basepath: str
) -> None:
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path) as f:
        markdown_content = f.read()

    with open(template_path) as f:
        template_content = f.read()

    content_html = markdown_to_html_node(markdown_content).to_html()
    title = extract_title(markdown_content)

    prefix = basepath.rstrip("/") + "/"
    page_html = (
        template_content.replace("{{ Title }}", title)
        .replace("{{ Content }}", content_html)
        .replace('href="/', f'href="{prefix}')
        .replace('src="/', f'src="{prefix}')
    )

    dest_dir = os.path.dirname(dest_path)
    if dest_dir:
        os.makedirs(dest_dir, exist_ok=True)

    with open(dest_path, "w") as f:
        f.write(page_html)


def generate_pages_recursive(
    dir_path_content: str, template_path: str, dest_dir_path: str, basepath: str
) -> None:
    for entry in os.listdir(dir_path_content):
        from_path = os.path.join(dir_path_content, entry)
        dest_path = os.path.join(dest_dir_path, entry)
        if os.path.isdir(from_path):
            os.makedirs(dest_path, exist_ok=True)
            generate_pages_recursive(from_path, template_path, dest_path, basepath)
        elif entry.endswith(".md"):
            html_dest_path = os.path.splitext(dest_path)[0] + ".html"
            generate_page(from_path, template_path, html_dest_path, basepath)


def copy_static(source_dir_path: str, dest_dir_path: str) -> None:
    if not os.path.exists(dest_dir_path):
        os.mkdir(dest_dir_path)

    for filename in os.listdir(source_dir_path):
        from_path = os.path.join(source_dir_path, filename)
        dest_path = os.path.join(dest_dir_path, filename)
        print(f" * {from_path} -> {dest_path}")
        if os.path.isfile(from_path):
            shutil.copy2(from_path, dest_path)
        else:
            copy_static(from_path, dest_path)
