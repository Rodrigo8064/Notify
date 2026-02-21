from ninja import Schema
from datetime import datetime


class OrderSchema(Schema):
    event_type: str
    timestamp: datetime
    product: str
    product_selling_price: float
    product_cost_price: float
    quantity: int
    description: str
