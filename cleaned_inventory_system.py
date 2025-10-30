"""
Inventory system — cleaned version for static analysis lab.
Fixes: mutable default args, bare except, unsafe eval, file handling, type checks,
naming (PEP8), logging, input validation, and robustness.
"""

from __future__ import annotations

import json
import logging
from datetime import datetime
from typing import Dict, List

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# Global inventory store (kept for lab scope)
stock_data: Dict[str, int] = {}


def add_item(item: str, qty: int, logs: List[str] | None = None) -> None:
    if not isinstance(item, str) or not item.strip():
        raise ValueError("item must be a non-empty string")
    if not isinstance(qty, int) or qty < 0:
        raise ValueError("qty must be a non-negative integer")

    stock_data[item] = stock_data.get(item, 0) + qty

    if logs is not None:
        logs.append(f"{datetime.now()}: Added {qty} of {item}")


def remove_item(item: str, qty: int) -> None:
    if not isinstance(item, str) or not item.strip():
        raise ValueError("item must be a non-empty string")
    if not isinstance(qty, int) or qty <= 0:
        raise ValueError("qty must be a positive integer")

    if item not in stock_data:
        logger.warning("Tried removing from missing item: %s", item)
        return

    new_qty = stock_data[item] - qty
    if new_qty <= 0:
        del stock_data[item]
        logger.info("Removed %s completely (<= 0 left).", item)
    else:
        stock_data[item] = new_qty


def get_qty(item: str) -> int:
    if not isinstance(item, str) or not item.strip():
        raise ValueError("item must be a non-empty string")
    return stock_data.get(item, 0)


def load_data(file_path: str = "inventory.json") -> None:
    global stock_data
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict) or not all(
            isinstance(k, str) and isinstance(v, int) for k, v in data.items()
        ):
            raise ValueError("inventory data must be a dict[str, int]")
        stock_data = data
        logger.info("Loaded inventory from %s", file_path)
    except FileNotFoundError:
        logger.warning("No existing inventory file found at %s; starting empty.", file_path)
        stock_data = {}
    except (json.JSONDecodeError, ValueError) as exc:
        logger.error("Failed to parse %s: %s", file_path, exc)
        stock_data = {}


def save_data(file_path: str = "inventory.json") -> None:
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(stock_data, f, indent=2, ensure_ascii=False)
    logger.info("Saved inventory to %s", file_path)


def print_report() -> None:
    print("Items Report")
    for name, qty in stock_data.items():
        print(f"{name} -> {qty}")


def check_low_items(threshold: int = 5) -> List[str]:
    if not isinstance(threshold, int) or threshold < 0:
        raise ValueError("threshold must be a non-negative integer")
    return [name for name, qty in stock_data.items() if qty < threshold]


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    logs: List[str] = []
    add_item("apple", 10, logs)
    add_item("banana", 2, logs)

    remove_item("apple", 3)
    remove_item("orange", 1)

    print(f"Apple stock: {get_qty('apple')}")
    print(f"Low items: {check_low_items(5)}")

    save_data()
    load_data()
    print_report()


if __name__ == "__main__":
    main()
