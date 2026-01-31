import PyInstaller.__main__
import os

root = os.path.dirname(os.path.abspath(__file__))
html_path = os.path.join(root, 'frontend', 'index.html')

PyInstaller.__main__.run([
    'app.py',
    '--onefile',
    '--windowed',
    '--name=PDFTools',
    '--add-data', f'{html_path}{os.pathsep}frontend',
    '--clean',
])
