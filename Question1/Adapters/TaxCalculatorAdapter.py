from Interfaces.FinanceData import FinanceData

class TaxCalculatorAdapter(FinanceData):

    def __init__(self, calculator):
        self._calculator = calculator

    def getData(self):
        data = self._calculator.getTaxData()
        print(f"Converting {data} to JSON")
        return '{"tax": 10000}'