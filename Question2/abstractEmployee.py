from abc import abstractmethod, ABC
from abstractPayment import iPaymentProcessor

#Abstract class for employee

class iEmployee(ABC):

    def __init__(self, processor: iPaymentProcessor):
        self._paymentProcessor = processor

    @abstractmethod
    def calculateSalary(self) -> float:
        pass

    #Here's where the bridge comes in :)
    def processPayment(self):
        amount = self.calculateSalary()
        self._paymentProcessor.processPayment(amount)