from abstractPayment import iPaymentProcessor

#Concrete Implementation for 3 Payment Methods

class BankTransfer(iPaymentProcessor):

    def processPayment(self, amount: float):
        print(f"Bank transfer: ${amount:.2f}")


class Cheque(iPaymentProcessor):

    def processPayment(self, amount: float):
        print(f"Cheque issued: ${amount:.2f}")


class DigitalWallet(iPaymentProcessor):

    def processPayment(self, amount: float):
        print(f"Digital wallet payment: ${amount:.2f}")