"""The receipt of Pizzeria Pomodoro.

It works, and it has tests. It was also written in a hurry, the night before the opening.
"""

TEXT_WIDTH = 28
AMOUNT_WIDTH = 8

EXTRA_EXPENSIVE = 25
EXTRA_NORMAL = 10

DELIVERY_FEE = 49
FREE_DELIVERY_FROM = 300

STUDENT_DISCOUNT = 0.1  # -10%
VAT_RATE = 0.12  # 12%

MENU = {"margherita": 85, "vesuvio": 95, "funghi": 95, "capricciosa": 105, "quattro stagioni": 115}

SIZE_FACTORS = {"small": 0.8, "medium": 1, "family": 2}


def receipt(order, student, delivery):
    """Return the receipt for an order, as text."""

    # Calculate total, delivery, and discount values
    subtotal = 0
    pizzas = []
    for pizza, size, extras in order:
        price = pizza_price(pizza, size)
        extra_price = extras_price(size, extras)
        subtotal += price + extra_price
        pizzas.append((pizza, size, extras, price, extra_price))

    discount = 0
    if student and subtotal > 0:
        discount = subtotal * STUDENT_DISCOUNT
    total = subtotal - discount

    fee = 0
    if delivery:
        fee = delivery_fee(total)
    total += fee

    # Create receipt lines from calculated values
    receipt_rows = []
    for pizza, size, extras, price, extra_price in pizzas:
        receipt_rows.extend(pizza_lines(pizza, size, extras, price, extra_price))

    receipt_rows.append("-" * (TEXT_WIDTH + AMOUNT_WIDTH))
    receipt_rows.append(line("Subtotal", subtotal))

    if student and subtotal > 0:
        receipt_rows.append(line("Student discount", -discount))
    if delivery:
        receipt_rows.append(line("Delivery", fee))

    receipt_rows.append("=" * (TEXT_WIDTH + AMOUNT_WIDTH))
    receipt_rows.append(line("Total", total))
    receipt_rows.append(line("of which VAT", vat_included(total)))

    return "\n".join(receipt_rows)


def vat_included(total):
    """Returns the vat portion of a total"""
    return total - total / (1 + VAT_RATE)


def delivery_fee(total):
    """Return the delivery fee or 0 if delivery is free"""
    return 0 if total >= FREE_DELIVERY_FROM else DELIVERY_FEE


def extras_price(size, extras):
    """Return the price of all the extras combined; double if family size"""
    price = 0

    for extra in extras:
        if extra == "prosciutto" or extra == "bufala":
            price += EXTRA_EXPENSIVE
        else:
            price += EXTRA_NORMAL

    if size == "family":
        price *= SIZE_FACTORS.get("family", 2)

    return price


def pizza_price(pizza, size):
    """Return the price of a pizza."""
    amount = MENU.get(pizza)
    if amount is None:
        raise ValueError("No such pizza: " + pizza)

    amount = amount * SIZE_FACTORS.get(size, 1)

    return amount


def pizza_lines(pizza, size, extras, price, extra_price):
    """Returns an array of formatted pizza lines for the receipt"""
    receipt_rows = []

    receipt_rows.append(line(f"{size.capitalize()} {pizza}", (price + extra_price)))
    if len(extras) > 0:
        receipt_rows.append("  + " + ", ".join(extras))

    return receipt_rows


def line(text, amount):
    """Return a line of the receipt: the text, then the amount, right-aligned"""
    return text.ljust(TEXT_WIDTH) + f"{amount:{AMOUNT_WIDTH}.2f}"
