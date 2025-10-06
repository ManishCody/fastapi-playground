from fastapi import FastAPI, HTTPException
from models import Product
import csv_operations

app = FastAPI()

# Initialize CSV file on startup
csv_operations.initialize_csv()

@app.get("/")
def greet():
    return {"message": "Welcome to Home page"}

@app.get("/products")
def get_products():
    """Get all products"""
    products = csv_operations.read_products()
    return {"total": len(products), "products": products}

@app.get("/product/{prod_id}")
def get_product_by_id(prod_id: int):
    """Get a single product by ID"""
    product = csv_operations.get_product_by_id(prod_id)
    if product:
        return product
    raise HTTPException(status_code=404, detail="Product not found")

@app.post("/products", status_code=201)
def add_product(product: Product):
    """Add a new product"""
    existing = csv_operations.get_product_by_id(product.id)
    if existing:
        raise HTTPException(status_code=400, detail="Product with this ID already exists")
    
    result = csv_operations.add_product(product)
    if result:
        return {"message": "Product added successfully", "product": result}
    raise HTTPException(status_code=400, detail="Failed to add product")

@app.put("/product/{prod_id}")
def update_product(prod_id: int, product: Product):
    """Update an existing product"""
    if product.id != prod_id:
        raise HTTPException(status_code=400, detail="Product ID in body must match URL parameter")
    
    result = csv_operations.update_product(prod_id, product)
    if result:
        return {"message": "Product updated successfully", "product": result}
    raise HTTPException(status_code=404, detail="Product not found")

@app.delete("/product/{prod_id}")
def delete_product(prod_id: int):
    """Delete a product"""
    result = csv_operations.delete_product(prod_id)
    if result:
        return {"message": "Product deleted successfully", "deleted_product": result}
    raise HTTPException(status_code=404, detail="Product not found")