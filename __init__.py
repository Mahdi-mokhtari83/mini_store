"""Product model for the mini store."""

from dataclasses import dataclass
import math
from typing import Any, Dict


@dataclass
class Product:
    """Represent a product with a name, price, stock, and category."""

    name: str
    price: float
    stock: int
    category: str = "General"

    def __post_init__(self) -> None:
        if not isinstance(self.name, str):
            raise ValueError("Product name must be text.")

        if not isinstance(self.category, str):
            raise ValueError("Category must be text.")

        self.name = self.name.strip()
        self.category = self.category.strip() or "General"

        if not self.name:
            raise ValueError("Product name cannot be empty.")

        if isinstance(self.price, bool) or not isinstance(
            self.price, (int, float)
        ):
            raise ValueError("Price must be a number.")

        if not math.isfinite(float(self.price)) or self.price < 0:
            raise ValueError("Price must be finite and non-negative.")

        if isinstance(self.stock, bool) or not isinstance(self.stock, int):
            raise ValueError("Stock must be a whole number.")

        if self.stock < 0:
            raise ValueError("Stock cannot be negative.")

        self.price = float(self.price)

    def to_dict(self) -> Dict[str, Any]:
        """Convert the product to a JSON-compatible dictionary."""

        return {
            "name": self.name,
            "price": self.price,
            "stock": self.stock,
            "category": self.category,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Product":
        """Create a product from a JSON-compatible dictionary."""

        return cls(
            name=data["name"],
            price=data["price"],
            stock=data["stock"],
            category=data.get("category", "General"),
        )

    def __str__(self) -> str:
        """Return a readable product description."""

        return (
            f"{self.name} | {self.category} | "
            f"${self.price:.2f} | Stock: {self.stock}"
        )