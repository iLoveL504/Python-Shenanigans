import sys
import pyfiglet
from GundamStore.UI.options import options
from rich.console import Console
from rich.table import Table
from models.Products import ProductRepository
from pathlib import Path
from db.dbconnect import create_connection
from pynput import keyboard
PROJECT_ROOT = Path(__file__).parent.parent

console = Console()
# Global variable to track current page
current_page = 0
listener = None

def on_press(key):
    global current_page, listener
    
    try:
        if key == keyboard.Key.right:
            # Next page
            listener.stop()  # Stop current listener
            inventory_page(current_page + 1)
        elif key == keyboard.Key.left and current_page > 0:
            # Previous page
            listener.stop()
            inventory_page(current_page - 1)
        elif key.char.lower() == 'e':
            # Exit navigation mode
            listener.stop()
            display_menu()
        elif key.char.lower() == 'q':
            # Quit program
            listener.stop()
            sys.exit()
    except AttributeError:
        # Special keys don't have .char attribute
        pass

def inventory_page(page=0):
    global current_page, listener
    
    current_page = page
    conn = ProductRepository(create_connection())
    products = conn.product_pagination(page)
    
    # Clear screen for better UX (optional)
    console.clear()
    
    # Display header
    text = 'Inventory'
    ascii_text = pyfiglet.figlet_format(text, font='standard')
    print(ascii_text)
    
    # Create table
    table = Table(title="Product Inventory", border_style="blue", header_style="bold cyan")
    table.add_column("Product Name", justify="right", style="cyan", no_wrap=True)
    table.add_column("Quantity", justify="right", style="cyan", no_wrap=True)
    table.add_column("Price", justify="right", style="cyan", no_wrap=True)

    for product in list(products):
        table.add_row(str(product.product), str(product.quantity), str(product.price))
    
    console.print(table)
    
    # Navigation info
    console.print(f"\n{'◀️ [LEFT]' if page > 0 else '       '}  Page {page}  [RIGHT] ▶️", 
                  style="bold yellow")
    console.print("[E] Back to Menu  |  [Q] Quit", style="dim")
    console.print("\nPress arrow keys to navigate...", style="italic")
    
    # Start keyboard listener
    listener = keyboard.Listener(on_press=on_press)
    listener.start()
    listener.join()  # Wait for listener to finish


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

# def inventory_page(page=0):
    text = 'Inventory'
    ascii_text = pyfiglet.figlet_format(text, font='standard')
    max_width = max([len(k) for k in options])
    conn = ProductRepository(create_connection())
    products = conn.product_pagination(page)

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

    print(f"{'◀️[<]' if page > 0 else " "}  {page}  [>]▶️")
    print('Press [E] to enable navigattion mode')
    key = input('Navigate table using [<] [>]: ')
    def on_press(key):
        if key == 'right':
            inventory_page(page + 1)
        elif key == 'left':
            if page > 0:
                inventory_page(page - 1)

    listener = keyboard.Listener(
        on_press=on_press,
        on_release=on_release)
    listener.start()

    if key.casefold() == 'e'.casefold():
        navigation_buttons()


def navigation_buttons(page='default'):
    print('')
    print('❌ Exit [E]')
    command = input('Enter key to navigate to a page: ')


    if command == "":
        print('hi')
        display_menu()
    elif command.casefold() == 'i'.casefold():
        inventory_page()
    elif command.casefold() == 'e'.casefold():
        print('Exiting...')
        sys.exit()