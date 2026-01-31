import webview
import os
import sys


def get_html_path():
    if getattr(sys, '_MEIPASS', None):
        # Running from PyInstaller bundle
        return os.path.join(sys._MEIPASS, 'frontend', 'index.html')
    return os.path.join(os.path.dirname(__file__), 'frontend', 'index.html')


def main():
    html_path = get_html_path()
    webview.create_window(
        'PDF Tools',
        html_path,
        width=1100,
        height=750,
        min_size=(800, 500),
    )
    webview.start()


if __name__ == '__main__':
    main()
