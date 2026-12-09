CATEGORIES = ("coffee", "tea", "food")


class MenuItem:
    def __init__(self, code, name, category, price, stock):
        self.code = code
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock

    def can_sell(self, quantity):
        return 1 <= quantity <= self.stock

    def sell(self, quantity):
        if not self.can_sell(quantity):
            return False
        self.stock -= quantity
        return True

    def to_line(self):
        return f"{self.code}|{self.name}|{self.category}|{self.price:.2f}|{self.stock}"

    def __str__(self):
        return f"{self.code:<4} {self.name:<14} {self.category:<8} {self.price:>6.2f} TRY   stock: {self.stock}"


class Order:
    def __init__(self, order_id, customer):
        self.order_id = order_id
        self.customer = customer
        self.lines = []          

    def add(self, item, quantity):
        if not item.sell(quantity):
            return False
        line_total = item.price * quantity
        self.lines.append((item.code, item.name, quantity, line_total))
        return True

    def subtotal(self):
        total = 0
        for code, name, quantity, line_total in self.lines:
            total += line_total
        return total

    def discount(self):
        if self.subtotal() >= 300:
            return self.subtotal() * 0.10
        return 0

    def total(self):
        return self.subtotal() - self.discount()

    def to_line(self):
        pairs = [f"{code}:{quantity}" for code, name, quantity, line_total in self.lines]
        return f"{self.order_id}|{self.customer}|{','.join(pairs)}|{self.total():.2f}"

    def receipt(self):
        text = [f"--- Order {self.order_id}: {self.customer} ---"]
        for code, name, quantity, line_total in self.lines:
            label = f"{quantity} x {name}"
            text.append(f"{label:<21}{line_total:>6.2f} TRY")
        text.append(f"Subtotal: {self.subtotal():.2f} TRY")
        text.append(f"Discount: {self.discount():.2f} TRY")
        text.append(f"Total: {self.total():.2f} TRY")
        return "\n".join(text)
