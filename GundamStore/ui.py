import sys
import os
import random

from pathlib import Path
PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
print(sys.path)

from GundamStore.gundam_inventory import Product, Inventory

def main():
    inventory = Inventory()

    gundam1 = Product('HGAU 0001', 'HG Justice Gundam', 1200.00, 5)
    gundam2 = Product('HGAU 0002', 'HG Demise Gundam', 1200.00, 7)
    gundam3 = Product('HGAU 0003', 'HG Aegis Gundam', 1200.00, 3)
    inventory.add_product(gundam1)
    inventory.add_product(gundam2)
    inventory.add_product(gundam3)

    print(inventory._items)
    inventory.display_inventory()
    print(list(inventory._items.keys()))

if __name__ == '__main__':
    main()