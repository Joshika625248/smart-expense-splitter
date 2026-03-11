class ExpenseSplitter:

    def __init__(self):
        self.expenses = {}

    def add_expense(self, person, amount):
        if person not in self.expenses:
            self.expenses[person] = 0
        self.expenses[person] += amount

    def calculate_settlement(self):

        total = sum(self.expenses.values())
        people = len(self.expenses)

        share = total / people

        balance = {}

        for person in self.expenses:
            balance[person] = self.expenses[person] - share

        creditors = []
        debtors = []

        for person, amount in balance.items():
            if amount > 0:
                creditors.append([person, amount])
            elif amount < 0:
                debtors.append([person, -amount])

        transactions = []

        i = 0
        j = 0

        while i < len(debtors) and j < len(creditors):

            debtor, debt = debtors[i]
            creditor, credit = creditors[j]

            payment = min(debt, credit)

            transactions.append(f"{debtor} pays {payment:.2f} to {creditor}")

            debtors[i][1] -= payment
            creditors[j][1] -= payment

            if debtors[i][1] == 0:
                i += 1

            if creditors[j][1] == 0:
                j += 1

        return transactions


if __name__ == "__main__":

    splitter = ExpenseSplitter()

    splitter.add_expense("Alice", 120)
    splitter.add_expense("Bob", 80)
    splitter.add_expense("Charlie", 40)

    results = splitter.calculate_settlement()

    for r in results:
        print(r)