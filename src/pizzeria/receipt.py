"""The receipt of Pizzeria Pomodoro.

It works, and it has tests. It was also written in a hurry, the night before the opening.
"""


def receipt(order, student, delivery):
    """Return the receipt for an order, as text."""
    receipt_rows = []
    subtotal = 0
    # order is a list of (pizza, size, extras)
    for pizza, size, extras in order:
        pizza_price = calculate_pizza_price(pizza, size)
        extra_price = 0
        for extra in extras:
            if extra == "prosciutto" or extra == "bufala":
                extra_price += 25
            else:
                extra_price += 10
        if size == "family":
            extra_price = extra_price * 2
        receipt_rows.append(
            (size.capitalize() + " " + pizza).ljust(28) + f"{pizza_price + extra_price:8.2f}"
        )
        if len(extras) > 0:
            receipt_rows.append("  + " + ", ".join(extras))
        subtotal = subtotal + pizza_price + extra_price
    receipt_rows.append("-" * 36)
    receipt_rows.append("Subtotal".ljust(28) + f"{subtotal:8.2f}")
    total = subtotal
    # 10 % off for students and seniors
    if student and subtotal > 0:
        discount = subtotal * 0.1
        receipt_rows.append("Student discount".ljust(28) + f"{-discount:8.2f}")
        total = subtotal - discount
    if delivery:
        if total >= 300:
            receipt_rows.append("Delivery".ljust(28) + f"{0:8.2f}")
        else:
            receipt_rows.append("Delivery".ljust(28) + f"{49:8.2f}")
            total = total + 49
    receipt_rows.append("=" * 36)
    receipt_rows.append("Total".ljust(28) + f"{total:8.2f}")
    receipt_rows.append("of which VAT".ljust(28) + f"{total - total / 1.12:8.2f}")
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
        amount = amount * 0.8
    elif size == "family":
        amount = amount * 2
    # x = x * 1.25 for the big one, if we get bigger boxes
    return amount
