import sys
import pyfiglet
from GundamStore.UI.options import options
from rich.console import Console
from rich.table import Table
from models.Products import ProductRepository
from pathlib import Path
from db.dbconnect import create_connection
PROJECT_ROOT = Path(__file__).parent.parent

console = Console()



def display_menu():
    # Menu styles
    # console.print('=' * 4 + ' HOBBY STORE SIMULATION ' + '=' * 4, style='magenta')
    text = 'Main Menu'
    ascii_text = pyfiglet.figlet_format(text, font='standard')
    max_width = max([len(k) for k in options])
    print(ascii_text)
    for key, item in options.items():
        console.print(f'{item['icon']}  {key:<{max_width}} - {item['Key']}', style=item['color'])

    navigation_buttons('menu')

def inventory_page():
    text = 'Inventory'
    ascii_text = pyfiglet.figlet_format(text, font='standard')
    max_width = max([len(k) for k in options])
    conn = ProductRepository(create_connection())
    products = conn.product_pagination()

    print(ascii_text)
    print(list)
    print('Welcome to the inventory page')
    table = Table(title="Product Inventory", border_style="blue", header_style="bold cyan")
    table.add_column("Product Name", justify="right", style="cyan", no_wrap=True)
    table.add_column("Quantity", justify="right", style="cyan", no_wrap=True)
    table.add_column("Price", justify="right", style="cyan", no_wrap=True)

    for product in list(products):
        table.add_row(str(product.product), str(product.quantity), str(product.price))
    console.print(table)
    navigation_buttons()


def navigation_buttons(page='default'):
    print('')
    print('❌ Exit [E]')
    nextPage = input('Enter key to navigate to a page: ')
    if nextPage == "":
        print('hi')
        display_menu()
    elif nextPage.casefold() == 'i'.casefold():
        inventory_page()
    elif nextPage.casefold() == 'e'.casefold():
        print('Exiting...')
        sys.exit()