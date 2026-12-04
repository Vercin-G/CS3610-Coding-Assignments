from Interfaces.FinanceData import FinanceData

class CreditAuthorizationAdapter(FinanceData):

    def __init__(self, service):
        self._service = service

    def getData(self):
        return self._service.getCreditData()
