from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


# Product Model
class Product(BaseModel):
    product_id: int
    name: str
    category: str
    price: float
    stock: int


# Order Model
class Order(BaseModel):
    order_id: int
    customer_name: str
    product_id: int
    quantity: int


# Sample Products
Products = [
    Product(
        product_id=101,
        name="Laptop",
        category="Electronics",
        price=55000,
        stock=10
    ),
    Product(
        product_id=102,
        name="Mobile",
        category="Electronics",
        price=20000,
        stock=15
    ),
    Product(
        product_id=103,
        name="Headphones",
        category="Accessories",
        price=1500,
        stock=20
    )
]


# Empty Orders List
Orders = []


# 1. View All Products
@app.get("/Products")
def get_products():
    return Products


# 2. Search Product by ID
@app.get("/Products/{product_id}")
def search_product(product_id: int):

    for product in Products:
        if product.product_id == product_id:
            return product

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )


# 3. Search Product by Name
@app.get("/Search/{product_name}")
def search_by_name(product_name: str):

    result = []

    for product in Products:
        if product_name.lower() in product.name.lower():
            result.append(product)

    if not result:
        raise HTTPException(
            status_code=404,
            detail="No matching products found"
        )

    return result


# 4. Add New Product
@app.post("/Products")
def add_product(new_product: Product):

    for product in Products:
        if product.product_id == new_product.product_id:
            raise HTTPException(
                status_code=400,
                detail="Product ID already exists"
            )

    Products.append(new_product)

    return {
        "message": "Product added successfully",
        "product": new_product
    }


# 5. Place an Order
@app.post("/Orders")
def place_order(new_order: Order):

    # Check whether order ID already exists
    for order in Orders:
        if order.order_id == new_order.order_id:
            raise HTTPException(
                status_code=400,
                detail="Order ID already exists"
            )

    # Check whether product exists
    for index, product in enumerate(Products):

        if product.product_id == new_order.product_id:

            # Check quantity
            if new_order.quantity <= 0:
                raise HTTPException(
                    status_code=400,
                    detail="Quantity must be greater than zero"
                )

            # Check stock availability
            if product.stock < new_order.quantity:
                raise HTTPException(
                    status_code=400,
                    detail="Insufficient stock"
                )

            # Reduce product stock
            Products[index] = product.model_copy(
                update={
                    "stock": product.stock - new_order.quantity
                }
            )

            # Add order
            Orders.append(new_order)

            return {
                "message": "Order placed successfully",
                "order": new_order,
                "total_price": product.price * new_order.quantity
            }

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )


# View All Orders
@app.get("/Orders")
def get_orders():
    return Orders


# 6. Cancel an Order
@app.delete("/Orders/{order_id}")
def cancel_order(order_id: int):

    for index, order in enumerate(Orders):

        if order.order_id == order_id:

            # Restore product stock
            for p_index, product in enumerate(Products):

                if product.product_id == order.product_id:

                    Products[p_index] = product.model_copy(
                        update={
                            "stock": product.stock + order.quantity
                        }
                    )

                    break

            # Delete order
            cancelled_order = Orders.pop(index)

            return {
                "message": "Order cancelled successfully",
                "order": cancelled_order
            }

    raise HTTPException(
        status_code=404,
        detail="Order not found"
    )