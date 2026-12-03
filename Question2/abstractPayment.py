from abc import abstractmethod, ABC

#Abstract class for payment processor

class iPaymentProcessor(ABC):

    @abstractmethod
    def processPayment(self, amount: float):
        pass
