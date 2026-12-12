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

SIZE_SMALL_ADJUST = -0.2  # -20%
SIZE_LARGE_ADJUST = 1  # +100%

VAT_RATE = 0.12  # 12%


def receipt(order, student, delivery):
    """Return the receipt for an order, as text."""
    receipt_rows = []
    subtotal = 0
    for pizza, size, extras in order:
        pizza_price = calculate_pizza_price(pizza, size)
        extra_price = 0
        for extra in extras:
            if extra == "prosciutto" or extra == "bufala":
                extra_price += EXTRA_EXPENSIVE
            else:
                extra_price += EXTRA_NORMAL
        if size == "family":
            extra_price = extra_price * 2
        receipt_rows.append(line(f"{size.capitalize()} {pizza}", (pizza_price + extra_price)))
        if len(extras) > 0:
            receipt_rows.append("  + " + ", ".join(extras))
        subtotal = subtotal + pizza_price + extra_price
    receipt_rows.append("-" * (TEXT_WIDTH + AMOUNT_WIDTH))
    receipt_rows.append(line("Subtotal", subtotal))
    total = subtotal
    if student and subtotal > 0:
        discount = subtotal * STUDENT_DISCOUNT
        receipt_rows.append(line("Student discount", -discount))
        total = subtotal - discount
    if delivery:
        if total >= FREE_DELIVERY_FROM:
            receipt_rows.append(line("Delivery", 0))
        else:
            receipt_rows.append(line("Delivery", DELIVERY_FEE))
            total = total + DELIVERY_FEE
    receipt_rows.append("=" * (TEXT_WIDTH + AMOUNT_WIDTH))
    receipt_rows.append(line("Total", total))
    receipt_rows.append(line("of which VAT", (total - total / (1 + VAT_RATE))))
    return "\n".join(receipt_rows)


def line(text, amount):
    """Return a line of the receipt: the text, then the amount, right-aligned"""
    return text.ljust(TEXT_WIDTH) + f"{amount:{AMOUNT_WIDTH}.2f}"


def calculate_pizza_price(pizza, size):
    """Return the price of a pizza."""
    if pizza == "margherita":
        amount = 85
    elif pizza == "vesuvio" or pizza == "funghi":
        amount = 95
    elif pizza == "capricciosa":
        amount = 105
    elif pizza == "quattro stagioni":
        amount = 115
    else:
        raise ValueError("No such pizza: " + pizza)
    if size == "small":
        amount = amount * (1 + SIZE_SMALL_ADJUST)
    elif size == "family":
        amount = amount * (1 + SIZE_LARGE_ADJUST)
    return amount
