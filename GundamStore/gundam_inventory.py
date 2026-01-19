class Product:
    def __init__(self, product_id, name, price, quantity):
        # Store in private attributes with underscore
        self._product_id = product_id
        self._name = name
        self._price = price
        self._quantity = quantity
    
    @property
    def product_id(self):
        """Get product ID"""
        return self._product_id  # ✅ Returns private attribute
    
    @product_id.setter
    def product_id(self, value):
        """Set product ID with validation"""
        if not value or not isinstance(value, str):
            raise ValueError("Product ID must be a non-empty string")
        self._product_id = value  # ✅ Sets private attribute
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if not value or not isinstance(value, str):
            raise ValueError("Name must be a non-empty string")
        self._name = value
    
    @property
    def price(self):
        return self._price
    
    @price.setter
    def price(self, value):
        if not isinstance(value, (int, float)):
            raise ValueError("Price must be a number (int or float)")
        if value < 0:
            raise ValueError("Price must be a positive number")
        self._price = value
    
    @property
    def quantity(self):
        return self._quantity
    
    @quantity.setter
    def quantity(self, value):
        if not isinstance(value, int):
            raise ValueError("Quantity must be an integer")
        if value < 0:
            raise ValueError("Quantity must be a positive number")
        self._quantity = value
    
    def __str__(self):
        return f"{self.name} (ID: {self.product_id}) - ${self.price:.2f} - Qty: {self.quantity}"
    
class LimitedProduct(Product):
    pass


class Inventory:
    def __init__(self):
        self._items = {}
        self._transactions = []

    def _items(self):
        return self._items
    
    def add_product(self, product):
        if product.product_id not in self._items:
            self._items[product.product_id] = product
            return True
        return False
    
    def display_inventory(self):
        print("=" * 50)
        print("Product Inventory")
        print("=" * 50)
        for keys, items in self._items.items():
            print(items)
    

    