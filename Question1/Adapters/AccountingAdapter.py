from Interfaces.FinanceData import FinanceData

class AccountingAdapter(FinanceData):

    def __init__(self, accounting):
        self._accounting = accounting

    def getData(self):
        data = self._accounting.getAccountingData()
        print(f"Converting {data} to JSON")
        return '{"revenue": 75000}'
