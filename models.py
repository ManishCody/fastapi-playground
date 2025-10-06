from pydantic import BaseModel

class Product(BaseModel):
    id: int
    name: str
    price: float
    brand: str
    category: str
    description: str
    rating: float