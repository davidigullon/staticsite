from markdown_to_html_node import markdown_to_html_node
from extract_title import extract_title
import os

def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path) as file:
        markdown_content = file.read()
    with open(template_path) as file:
        template_content = file.read()
    markdown = markdown_to_html_node(markdown_content)
    html_content = markdown.to_html()
    title = extract_title(markdown_content)
    final_html = template_content.replace("{{ Title }}", title).replace("{{ Content }}", html_content)
    final_basepath = final_html.replace('href="/', f'href="{basepath}').replace('src="/', f'src="{basepath}')
    directory = os.path.dirname(dest_path)
    os.makedirs(directory, exist_ok=True)
    with open(dest_path, "w") as file:
        file.write(final_basepath)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    for item in os.listdir(dir_path_content):
        full_source = os.path.join(dir_path_content, item)
        full_destination = os.path.join(dest_dir_path, item)
        if os.path.isfile(full_source):
            if full_source.endswith(".md"):
                destination_path = full_destination.replace(".md", ".html")
                generate_page(full_source, template_path, destination_path, basepath)
        else:
            generate_pages_recursive(full_source, template_path, full_destination, basepath)


                                        