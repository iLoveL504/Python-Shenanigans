import sys
import os
import random
import pyfiglet
from models.Products import ProductRepository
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
from UI.pages import display_menu
from db.dbconnect import create_connection

def main():
    text = 'Hobby store simulator'

    ascii_art = pyfiglet.figlet_format(text, font="standard")
    console.print(ascii_art)
    conn = create_connection()
    # curr = conn.cursor()
    product_repo = ProductRepository(conn)
    # product_repo.get_all_products()

    # curr.execute("select * from products limit 5 offset 20;")
    # products = curr.fetchall()
    # print(products)
    # if conn:
    #     curr.close()
    #     conn.close()

    display_menu()


if __name__ == '__main__':
    main()