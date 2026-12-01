import sys
import os
import flet as ft
from app import App
#main.py, в пути поиска Python
if getattr(sys, 'frozen', False):
    # в скомпилированном .exe
    sys.path.insert(0, os.path.dirname(sys.executable))
else:
    # обычный скрипт
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main(page: ft.Page):
    App(page)

if __name__ == "__main__":
    ft.run(main)
