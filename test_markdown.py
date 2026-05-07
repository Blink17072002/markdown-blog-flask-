import markdown

md_text = """
# Hello World
This is a **Markdown** example with a [link](https://python.org).
* Item 1
* Item 2
"""

html_output = markdown.markdown(md_text)
print(html_output)