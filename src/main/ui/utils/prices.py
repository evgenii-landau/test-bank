from src.main.ui.constants import TAX_RATE


def price_to_number(price: str) -> float:
    return float(price.replace("$", ""))


def calculate_tax(items_total: float) -> float:
    return round(items_total * TAX_RATE, 2)
