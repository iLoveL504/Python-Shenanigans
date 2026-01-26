import sys

from rich.console import Console

from pathlib import Path
PROJECT_ROOT = Path(__file__).parent.parent

console = Console()

options = {
    'Main Menu' :{
        'Key': 'M',
        'color': 'white'
    }, 
    'Stats' : {
        'Key': 'S',
        'color': 'red'
    }, 
    'Inventory': {
        'Key': 'I',
        'color': 'yellow'
    }, 
    'Setting': {
        'Key': 'S',
        'color': 'blue'
    }, 
    'Start Simulation': {
        'Key': 'X',
        'color': 'green'
    }}

def display_page(page='Main Menu'):
    # Menu styles
    # console.print('=' * 4 + ' HOBBY STORE SIMULATION ' + '=' * 4, style='magenta')


    max_width = max([len(k) for k in options])

    for key, item in options.items():
        console.print(f'{key:<{max_width}} - {item['Key']}', style=item['color'])

