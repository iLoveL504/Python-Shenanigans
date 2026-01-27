class Product:
    def __init__(self, id, product, product_id, price, quantity, series):
        self.id = id
        self.product = product
        self.product_id = product_id
        self.price = price
        self.series = series
        self.quantity = quantity

    def __repr__(self):
        return f"Product ({self.product}, {self.id}, {self.quantity})"

    @classmethod
    def from_db_row(cls, row):
        return cls(*row)
    
# Ok so this is like a product no this is like the model but as if you have a cursor in
# pgAdmin 😄
class ProductRepository:
    def __init__(self, conn):
        self.conn = conn

    def get_all_products(self):
        with self.conn.cursor() as curr:
            curr.execute("select * from products")
            products = []
            for row in curr.fetchall():
                product = Product.from_db_row(row)
                products.append(product)
                
            print(products)

    def product_pagination(self, page=0):
        with self.conn.cursor() as curr:
            curr.execute("select * from products limit 10 offset (%s)", (page*10,))
            products = []
            for row in curr.fetchall():
                product = Product.from_db_row(row)
                products.append(product)

            return products

    