"""Cart item model."""

from dataclasses import dataclass
from .product import Product


@dataclass
class CartItem:
    """Represent a product and its quantity in a shopping cart."""

    product: Product
    quantity: int

    def subtotal(self) -> float:
        """Calculate the subtotal for this item."""

        return self.product.price * self.quantity