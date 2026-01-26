import sys
import os
import random
import pyfiglet
from rich.console import Console
console = Console()

from pathlib import Path
PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
# print(Path(__file__))
# print(PROJECT_ROOT)
print('sdd')
print(sys.executable)

from GundamStore.gundam_inventory import Product, Inventory
from UI.pages import display_page
def main():
    text = 'Hobby store simulator'

    ascii_art = pyfiglet.figlet_format(text, font="standard")
    console.print(ascii_art)
    display_page('Main Menu')


if __name__ == '__main__':
    main()