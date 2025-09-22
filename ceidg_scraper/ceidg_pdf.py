from jinja2 import Environment, FileSystemLoader
from weasyprint import HTML, CSS

def generate_pdf(entries, output_pdf):
    # load html template
    env = Environment(loader=FileSystemLoader("."))
    template = env.get_template("pdf_template.html")

    # assign data to template
    rendered_html = template.render(entries=entries)

    # render pdf
    HTML(string=rendered_html, base_url=".").write_pdf(
        output_pdf,
        stylesheets=[CSS(filename="pdf_style.css")]
    )

    print(f"PDF generated: {output_pdf}")
