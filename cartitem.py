"""Shopping cart model."""

from typing import List, Optional
from .product import Product
from .cartitem import CartItem


class Cart:
    """Manage cart items and maintain correct product stock."""
    
    def __init__(self) -> None:
        self.items: List[CartItem] = []

    def add_to_cart(self, product: Product, quantity: int) -> None:
        
        """Add a product and reserve the requested stock."""

        if (
            isinstance(quantity, bool)
            or not isinstance(quantity, int)
            or quantity <= 0
        ):
            raise ValueError(
                "Quantity must be a positive whole number."
            )

        if quantity > product.stock:
            raise ValueError(
                f"Not enough stock. Available: {product.stock}."
            )

        existing: Optional[CartItem] = next(
            (
                item for item in self.items
                if item.product is product
            ),
            None,
        )

        if existing is None:
            self.items.append(CartItem(product, quantity))
        else:
            existing.quantity += quantity

        product.stock -= quantity

    def remove_from_cart(self, product_name: str) -> bool:
        """Remove an item and restore its reserved stock."""

        normalized = product_name.strip().casefold()

        for index, item in enumerate(self.items):

            if item.product.name.casefold() == normalized:

                item.product.stock += item.quantity

                del self.items[index]

                return True

        return False

    def view_cart(self) -> List[CartItem]:
        """Return a shallow copy of the cart items."""

        return list(self.items)

    def total_price(self) -> float:
        """Calculate the cart total."""

        return sum(
            item.subtotal()
            for item in self.items
        )

    def cancel(self) -> None:
        """Cancel the cart and restore all reserved stock."""

        for item in self.items:
            item.product.stock += item.quantity

        self.items.clear()

    def clear_after_checkout(self) -> None:
        """Clear purchased items without restoring their stock."""

        self.items.clear()