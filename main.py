"""Customer registration, authentication, and purchase-history persistence."""

import json
import os

from typing import Dict, List, Optional, Any

from models.customer import Customer


class CustomerManager:
    """Manage customer accounts stored in a separate JSON file."""

    def __init__(
        self,
        data_file: str = "customers_data.json",
    ) -> None:

        self.data_file = data_file

        self.customers: Dict[str, Customer] = {}

        self.load_data()

    def register(
        self,
        username: str,
        password: str,
    ) -> Customer:
        """Register a new customer account."""

        customer = Customer.create(
            username,
            password,
        )

        key = customer.username.casefold()

        if key in self.customers:
            raise ValueError(
                "That username is already registered."
            )

        self.customers[key] = customer

        self.save_data()

        return customer

    def login(
        self,
        username: str,
        password: str,
    ) -> Optional[Customer]:
        """Return the customer if credentials are correct."""

        if not isinstance(username, str):
            return None

        customer = self.customers.get(
            username.strip().casefold()
        )

        if (
            customer is not None
            and customer.verify_password(password)
        ):
            return customer

        return None

    def add_purchase(
        self,
        customer: Customer,
        items: List[Dict[str, Any]],
        total: float,
        purchase_date: str,
    ) -> None:
        """Append a completed purchase to the customer's history."""

        customer.purchase_history.append({
            "date": purchase_date,
            "items": items,
            "total": round(float(total), 2),
        })

        self.save_data()

    def save_data(self) -> None:
        """Save all customer accounts and purchase histories."""

        data = [
            customer.to_dict()
            for customer in self.customers.values()
        ]

        temporary_file = self.data_file + ".tmp"

        with open(
            temporary_file,
            "w",
            encoding="utf-8",
        ) as file:

            json.dump(
                data,
                file,
                ensure_ascii=False,
                indent=4,
            )

        os.replace(
            temporary_file,
            self.data_file,
        )

    def load_data(self) -> None:
        """Load customer accounts from JSON."""

        if not os.path.exists(self.data_file):
            self.customers = {}
            return

        try:
            with open(
                self.data_file,
                "r",
                encoding="utf-8",
            ) as file:

                data = json.load(file)

            if not isinstance(data, list):
                raise ValueError(
                    "Customer JSON must contain a list."
                )

            loaded: Dict[str, Customer] = {}

            for item in data:

                customer = Customer.from_dict(item)

                key = customer.username.casefold()

                if key in loaded:
                    raise ValueError(
                        "Duplicate customer usernames in JSON."
                    )

                loaded[key] = customer

            self.customers = loaded

        except (
            json.JSONDecodeError,
            KeyError,
            TypeError,
            ValueError,
        ) as error:

            raise RuntimeError(
                f"Could not load customer data "
                f"from '{self.data_file}': {error}"
            ) from error