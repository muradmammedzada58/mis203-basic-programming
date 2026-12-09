from cafe import Order, CATEGORIES
from storage import (
    load_menu, save_menu, append_order, load_orders, write_report, MENU_FILE
)


def show_menu(menu):
    for item in menu.values():
        print(item)


def take_order(menu):
    customer = input("Customer name: ").strip()
    customer = customer.replace("|", "")
    if customer == "":
        print("Customer name cannot be empty.")
        return

    order_id = len(load_orders()) + 1
    order = Order(order_id, customer)

    while True:
        code = input("Item code (or done): ").strip().upper()

        if code == "DONE":
            break

        if code not in menu:
            print("Unknown code.")
            continue

        try:
            quantity = int(input("Quantity: ").strip())
        except ValueError:
            print("Enter a whole number.")
            continue

        if quantity < 1:
            print("Quantity must be at least 1.")
            continue

        item = menu[code]
        if order.add(item, quantity):
            print(f"Added: {quantity} x {item.name}")
        else:
            print(f"Not enough stock. Available: {item.stock}")

    if len(order.lines) == 0:
        print("Order cancelled (no items).")
        return

    print(order.receipt())
    append_order(order)
    save_menu(menu)


def show_history():
    orders = load_orders()
    if len(orders) == 0:
        print("No orders yet.")
        return

    for order_id, customer, items, total in orders:
        item_count = sum(items.values())
        print(f"{order_id} | {customer} | {item_count} items | {total:.2f} TRY")


def make_report(menu):
    orders = load_orders()

    order_count = len(orders)
    revenue = 0
    for order_id, customer, items, total in orders:
        revenue += total

    if order_count > 0:
        average = revenue / order_count
    else:
        average = 0

    sold = {}
    by_category = {}
    for category in CATEGORIES:
        by_category[category] = 0

    for order_id, customer, items, total in orders:
        for code, quantity in items.items():
            sold[code] = sold.get(code, 0) + quantity
            if code in menu:
                by_category[menu[code].category] += quantity

    lines = []
    lines.append(f"Orders: {order_count}")
    lines.append(f"Revenue: {revenue:.2f} TRY")
    lines.append(f"Average order: {average:.2f} TRY")

    if sold:
        best_code = max(sold, key=sold.get)
        if best_code in menu:
            best_name = menu[best_code].name
        else:
            best_name = best_code
        lines.append(f"Best seller: {best_name} ({sold[best_code]})")
    else:
        lines.append("Best seller: none")

    lines.append("Items sold by category:")
    for category, quantity in by_category.items():
        lines.append(f"  {category}: {quantity}")

    low = []
    for item in menu.values():
        if item.stock < 5:
            low.append(f"{item.name} ({item.stock})")
    if low:
        lines.append("Low stock: " + ", ".join(low))
    else:
        lines.append("Low stock: none")

    for line in lines:
        print(line)
    write_report(lines)
    print("Report saved to data/report.txt")


def main():
    if not MENU_FILE.exists():
        print("data/menu.txt not found. Create it first.")
        return

    menu = load_menu()
    print(f"Campus Cafe Order Desk - {len(menu)} items loaded")

    while True:
        print()
        command = input("menu / order / history / report / quit: ").strip().lower()

        if command == "menu":
            show_menu(menu)
        elif command == "order":
            take_order(menu)
        elif command == "history":
            show_history()
        elif command == "report":
            make_report(menu)
        elif command == "quit":
            print("Goodbye.")
            break
        else:
            print("Unknown command.")


main()