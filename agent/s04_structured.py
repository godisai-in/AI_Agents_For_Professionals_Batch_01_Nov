"""Session 4: get an object your program can use instead of a paragraph."""

from typing import Literal

from pydantic import BaseModel, Field
from stall import MENU, model


class Line(BaseModel):
    item: Literal["tea", "coffee", "vada", "bun"]
    quantity: int = Field(ge=1, description="how many of this item")


class Order(BaseModel):
    lines: list[Line]


reader = model.with_structured_output(Order)

for text in [
    "Two vadas and a tea please",
    "3 coffee, 2 bun",
    "one tea... no, make that four teas",
]:
    order = reader.invoke(f"Extract the order from this message: {text}")
    print("Order : ", type(order))
    total = sum(MENU[line.item] * line.quantity for line in order.lines)
    print(text)
    print(
        "   ",
        [(line.item, line.quantity) for line in order.lines],
        "->",
        total,
        "rupees",
    )
