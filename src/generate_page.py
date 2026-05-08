import os

from gencontent import extract_title
from markdown_blocks import markdown_to_html_node


def generate_page(from_path, template_path, dest_path, basepath="/"):
    """
    Generates an HTML page from a markdown file and a template.

    Args:
        from_path (str): Path to the markdown file
        template_path (str): Path to the HTML template file
        dest_path (str): Path where the generated HTML file should be saved
        basepath (str): Base path for the site (default: "/")

    Raises:
        FileNotFoundError: If the input files don't exist
    """
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    # Read the markdown file
    with open(from_path, "r") as markdown_file:
        markdown_content = markdown_file.read()

    # Read the template file
    with open(template_path, "r") as template_file:
        template_content = template_file.read()

    # Convert markdown to HTML
    html_content = markdown_to_html_node(markdown_content).to_html()

    # Extract the title
    title = extract_title(markdown_content)

    # Replace placeholders in the template
    final_html = template_content.replace("{{ Title }}", title)
    final_html = final_html.replace("{{ Content }}", html_content)

    # Replace href="/ and src="/ with the basepath
    final_html = final_html.replace('href="/', f'href="{basepath}')
    final_html = final_html.replace('src="/', f'src="{basepath}')

    # Create the destination directory if it doesn't exist
    dest_directory = os.path.dirname(dest_path)
    if dest_directory:
        os.makedirs(dest_directory, exist_ok=True)

    # Write the final HTML to the destination file
    with open(dest_path, "w") as dest_file:
        dest_file.write(final_html)
