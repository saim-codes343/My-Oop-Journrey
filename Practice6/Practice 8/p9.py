def clean(n):
    """Show 100.0 as 100, but keep 100.5 as 100.5"""
    return int(n) if n == int(n) else n


class PaymentType:
    def __init__(self, payer, reference):
        self.payer = payer
        self.reference = reference

    def category(self):
        return "Generic Payment"

    def __str__(self):
        return f"Payer: {self.payer}\nReference: {self.reference}"


class CreditCard(PaymentType):
    def __init__(self, payer, reference, card_no, amount):
        super().__init__(payer, reference)
        self.card_no = card_no
        self.amount = amount

    def category(self):
        return "Credit Card"

    def process(self):
        return f"Credit card {self.card_no} charged {self.amount}"

    def fee(self):
        return self.amount * 2 / 100          # 2 %

    def __str__(self):
        return (super().__str__()
                + f"\nCard No: {self.card_no}\nAmount: {self.amount}")


class BankTransfer(PaymentType):
    def __init__(self, payer, reference, account_no, amount):
        super().__init__(payer, reference)
        self.account_no = account_no
        self.amount = amount

    def category(self):
        return "Bank Transfer"

    def process(self):
        return f"Bank transfer {self.account_no} transferred {self.amount}"

    def fee(self):
        return self.amount * 1 / 100          # 1 %

    def __str__(self):
        return (super().__str__()
                + f"\nAccount No: {self.account_no}\nAmount: {self.amount}")


class Cash(PaymentType):
    def __init__(self, payer, reference, amount):
        super().__init__(payer, reference)
        self.amount = amount

    def category(self):
        return "Cash"

    def process(self):
        return f"Cash payment of {self.amount} received"

    def fee(self):
        return 0

    def __str__(self):
        return super().__str__() + f"\nAmount: {self.amount}"


print("\n===== Task 5 =====")
payments = [
    CreditCard("Ali", "REF-1001", "1234-5678", 5000),
    BankTransfer("Sara", "REF-1002", "PK-001", 20000),
    Cash("Bilal", "REF-1003", 3000),
    CreditCard("Hina", "REF-1004", "9876-5432", 10000),
    BankTransfer("Usman", "REF-1005", "PK-002", 15000),
]
# NOTE: the task asks for 6 objects (two of each child class) but the sample
# output shows 5. Add one more Cash object to get the full six:
payments.append(Cash("Zara", "REF-1006", 2500))

total_amount = 0
total_fees = 0
for p in payments:
    print(p)                                  # calls __str__
    print(f"Type: {p.category()}")            # polymorphism
    print(f"Processed: {p.process()}")
    print(f"Fee: {clean(p.fee())}")
    total_amount += p.amount
    total_fees += p.fee()

print(f"Total Amount Collected: {total_amount}")
print(f"Total Fees: {clean(total_fees)}")
