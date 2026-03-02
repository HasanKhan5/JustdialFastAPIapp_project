from pydantic import BaseModel
from typing import List, Optional

# ----------- STORE SCHEMA ----------- #
class Store(BaseModel):
    Store_ID: int
    Store_Name: str
    Store_Address: str
    Store_Phone: Optional[str]
    Store_Link: str

# ----------- PRODUCT SCHEMA ----------- #
class Product(BaseModel):
    Store_ID: int
    Product_Name: str
    Product_Link: str

# ----------- API RESPONSES ----------- #
class ScrapeResponse(BaseModel):
    status: str
    limit: int
    message: str

class DataResponse(BaseModel):
    stores: List[Store]
    products: List[Product]
