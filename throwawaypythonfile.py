def calculate_total_price(price, tax_rate=0.05):
    """
    Calculates the final price of an item including tax.
    Uses a default parameter for the tax rate.
    """
    tax_amount = price * tax_rate
    final_price = price + tax_amount
    return final_price


def get_order_summary(item_name, final_price):
    """
    Formats and returns a text summary of the order.
    """
    return f"Order Summary: {item_name} costs ${final_price:.2f} after tax."


def main():
    """
    The main coordinator function to execute the program logic.
    Motu aur Patlu kidnap ho chuke hai!
    """
    # 1. Define sample data
    item = "Wireless Headphones"
    base_price = 80.00
    custom_tax = 0.08  # 8% tax rate

    # 2. Call the calculation function using a custom tax rate
    total1 = calculate_total_price(base_price, custom_tax)
    summary1 = get_order_summary(item, total1)
    print(summary1)

    # 3. Call the calculation function using the default tax rate (5%)
    total2 = calculate_total_price(base_price)
    summary2 = get_order_summary(item, total2)
    print(summary2)


# The standard entry point that ensures main() runs when the script is executed
if __name__ == "__main__":
    main()
