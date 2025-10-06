import csv
import os
from models import Product

CSV_FILE = "products.csv"

def initialize_csv():
    """Create CSV file with headers if it doesn't exist"""
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['id', 'name', 'price', 'brand', 'category', 'description', 'rating'])
        
        # Add initial products
        initial_products = [
            [1, "Laptop", 70000, "Dell", "Electronics", "A high-performance laptop", 4.5],
            [2, "Smartphone", 30000, "Samsung", "Electronics", "A latest model smartphone", 4.7],
            [3, "Headphones", 5000, "Sony", "Electronics", "Noise-cancelling headphones", 4.3],
            [4, "Coffee Maker", 8000, "Philips", "Home Appliances", "Automatic coffee maker", 4.0],
            [5, "Blender", 6000, "LG", "Home Appliances", "High-speed blender", 4.2],
            [6, "Running Shoes", 4000, "Nike", "Footwear", "Comfortable running shoes", 4.6],
        ]
        
        with open(CSV_FILE, 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(initial_products)

def read_products():
    """Read all products from CSV"""
    products = []
    try:
        with open(CSV_FILE, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                product = Product(
                    id=int(row['id']),
                    name=row['name'],
                    price=float(row['price']),
                    brand=row['brand'],
                    category=row['category'],
                    description=row['description'],
                    rating=float(row['rating'])
                )
                products.append(product)
    except FileNotFoundError:
        initialize_csv()
        return read_products()
    return products

def write_products(products):
    """Write all products to CSV"""
    with open(CSV_FILE, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['id', 'name', 'price', 'brand', 'category', 'description', 'rating'])
        for product in products:
            writer.writerow([
                product.id,
                product.name,
                product.price,
                product.brand,
                product.category,
                product.description,
                product.rating
            ])

def get_product_by_id(prod_id: int):
    """Get a single product by ID"""
    products = read_products()
    for product in products:
        if product.id == prod_id:
            return product
    return None

def add_product(product: Product):
    """Add a new product to CSV"""
    products = read_products()
    
    # Check if ID already exists
    for p in products:
        if p.id == product.id:
            return None
    
    products.append(product)
    write_products(products)
    return product

def update_product(prod_id: int, updated_product: Product):
    """Update an existing product"""
    products = read_products()
    
    for i, product in enumerate(products):
        if product.id == prod_id:
            products[i] = updated_product
            write_products(products)
            return updated_product
    return None

def delete_product(prod_id: int):
    """Delete a product by ID"""
    products = read_products()
    
    for i, product in enumerate(products):
        if product.id == prod_id:
            deleted_product = products.pop(i)
            write_products(products)
            return deleted_product
    return None