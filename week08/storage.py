from pathlib import Path

from cafe import MenuItem, CATEGORIES

DATA = Path(__file__).resolve().parent / "data"
MENU_FILE = DATA / "menu.txt"
ORDERS_FILE = DATA / "orders.txt"
REPORT_FILE = DATA / "report.txt"


def load_menu():
    menu = {}
    with open(MENU_FILE, encoding="utf-8") as f:
        for number, line in enumerate(f, start=1):
            line = line.strip()
            parts = line.split("|")
            if len(parts) != 5:
                print(f"Skipped line {number}: {line}")
                continue
            code, name, category, price, stock = parts
            try:
                price = float(price)
                stock = int(stock)
            except ValueError:
                print(f"Skipped line {number}: {line}")
                continue
            if category not in CATEGORIES:
                print(f"Skipped line {number}: {line}")
                continue
            code = code.upper()
            menu[code] = MenuItem(code, name, category, price, stock)
    return menu


def save_menu(menu):
    with open(MENU_FILE, "w", encoding="utf-8") as f:
        for item in menu.values():
            f.write(item.to_line() + "\n")


def append_order(order):
    DATA.mkdir(exist_ok=True)
    with open(ORDERS_FILE, "a", encoding="utf-8") as f:
        f.write(order.to_line() + "\n")


def load_orders():
    orders = []
    if not ORDERS_FILE.exists():
        return orders
    with open(ORDERS_FILE, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            order_id, customer, items_text, total = line.split("|")
            items = {}
            for pair in items_text.split(","):
                code, quantity = pair.split(":")
                items[code] = int(quantity)
            orders.append((int(order_id), customer, items, float(total)))
    return orders


def write_report(lines):
    DATA.mkdir(exist_ok=True)
    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")
