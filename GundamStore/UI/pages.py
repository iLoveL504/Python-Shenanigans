import sys
import pyfiglet

from rich.console import Console

from pathlib import Path
PROJECT_ROOT = Path(__file__).parent.parent

console = Console()

options = {
    'Main Menu' :{
        'Key': 'M',
        'color': 'white',
        'icon': '💻'
    }, 
    'Stats' : {
        'Key': 'S',
        'color': 'cyan',
        'icon': '📊'
    }, 
    'Inventory': {
        'Key': 'I',
        'color': 'yellow',
        'icon': '🗃️ '
    }, 
    'Customers': {
        'Key': 'C',
        'color': 'violet',
        'icon': '👱'
    }, 
    'Transactions': {
        'Key': 'T',
        'color': 'red',
        'icon': '💹'
    }, 
    'Setting': {
        'Key': 'S',
        'color': 'blue',
        'icon': '🔧' 
    }, 
    'Start Simulation': {
        'Key': 'X',
        'color': 'green',
        'icon': '▶️ '
    }}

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
    print(ascii_text)
    print('Welcome to the inventory page')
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