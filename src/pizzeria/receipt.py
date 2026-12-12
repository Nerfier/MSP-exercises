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
        receipt_rows.append(
            (size.capitalize() + " " + pizza).ljust(TEXT_WIDTH)
            + f"{pizza_price + extra_price:{AMOUNT_WIDTH}.2f}"
        )
        if len(extras) > 0:
            receipt_rows.append("  + " + ", ".join(extras))
        subtotal = subtotal + pizza_price + extra_price
    receipt_rows.append("-" * (TEXT_WIDTH + AMOUNT_WIDTH))
    receipt_rows.append("Subtotal".ljust(TEXT_WIDTH) + f"{subtotal:{AMOUNT_WIDTH}.2f}")
    total = subtotal
    if student and subtotal > 0:
        discount = subtotal * STUDENT_DISCOUNT
        receipt_rows.append("Student discount".ljust(TEXT_WIDTH) + f"{-discount:{AMOUNT_WIDTH}.2f}")
        total = subtotal - discount
    if delivery:
        if total >= FREE_DELIVERY_FROM:
            receipt_rows.append("Delivery".ljust(TEXT_WIDTH) + f"{0:{AMOUNT_WIDTH}.2f}")
        else:
            receipt_rows.append("Delivery".ljust(TEXT_WIDTH) + f"{49:{AMOUNT_WIDTH}.2f}")
            total = total + DELIVERY_FEE
    receipt_rows.append("=" * (TEXT_WIDTH + AMOUNT_WIDTH))
    receipt_rows.append("Total".ljust(TEXT_WIDTH) + f"{total:{AMOUNT_WIDTH}.2f}")
    receipt_rows.append(
        "of which VAT".ljust(TEXT_WIDTH) + f"{total - total / (1 + VAT_RATE):{AMOUNT_WIDTH}.2f}"
    )
    return "\n".join(receipt_rows)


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
