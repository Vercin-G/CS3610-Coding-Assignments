from abc import ABC, abstractmethod

class FinanceData(ABC):

    @abstractmethod
    def getData(self):
        pass