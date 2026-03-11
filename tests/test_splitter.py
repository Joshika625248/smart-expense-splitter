from src.expense_splitter import ExpenseSplitter

def test_expense_split():

    splitter = ExpenseSplitter()

    splitter.add_expense("A",100)
    splitter.add_expense("B",50)
    splitter.add_expense("C",0)

    result = splitter.calculate_settlement()

    assert len(result) > 0