from Interfaces.FinanceData import FinanceData

class ForecastingModule:

    def processData(self, source: FinanceData):
        print("Processing:", source.getData())