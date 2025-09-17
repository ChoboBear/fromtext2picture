from pygments import highlight
from pygments.lexers import PythonLexer
from pygments.formatters import HtmlFormatter
import pdfkit
from pdf2image import convert_from_path
import os
from PIL import Image

def remove_empty_lines(file_path):
    with open(file_path, 'r') as file:
        lines = file.readlines()

    lines = [line for line in lines if line.strip()]
    
    with open(file_path, 'w') as file:
        file.writelines(lines)

code = """
def complex_example():
    for i in range(10):
        print(f"Number: {i}")
        if i % 2 == 0:
            print("Even number!")
"""

formatter = HtmlFormatter(style='monokai', linenos=False, full=True)
html_content = highlight(code, PythonLexer(), formatter)

adaptive_html = f"""
<!DOCTYPE html>
<html>
<head>
<style>
{formatter.get_style_defs('.highlight')}
html, body {{
    margin: 0;
    padding: 0;
    overflow: hidden;
}}
.highlight {{
    font-family: 'Courier New', monospace !important;
    font-size: 12px;
    line-height: 1.2;
    margin: 0;
    padding: 10px;
    background-color: #3C3F50 !important;
    white-space: pre;
}}
</style>
</head>
<body>
{html_content}
</body>
</html>
"""

with open('code.html', 'w') as f:
    f.write(adaptive_html)
remove_empty_lines('code.html')

config = pdfkit.configuration(wkhtmltopdf='D:\\wkhtmltopdf\\bin\\wkhtmltopdf.exe')
options = {
    'margin-top': '0',
    'margin-right': '0',
    'margin-bottom': '0',
    'margin-left': '0',
    'page-size': 'A4',
    'encoding': 'UTF-8',
    'quiet': '',
    'disable-smart-shrinking': ''
}

pdfkit.from_file('code.html', 'output.pdf', configuration=config, options=options)

poppler_path = r'D:\\poppler\\poppler-24.08.0\\Library\\bin'
images = convert_from_path(
    'output.pdf',
    poppler_path=poppler_path,
    transparent=True,
    fmt='png',
    dpi=300
)

if images:
    img = images[0]
    bbox = img.getbbox()
    if bbox:
        img = img.crop(bbox)

    width, height = img.size
    new_width = width // 3 
    img = img.crop((0, 0, new_width, height))  
    background = Image.new('RGBA', img.size, (60, 63, 80))
    background.paste(img, (0, 0), img)
    background.save('code_snippet.png', dpi=(300, 300), quality=95)
    print(f"Final image size: {background.size}")
