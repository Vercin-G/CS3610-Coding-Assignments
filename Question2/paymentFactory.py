from payments import *

class PaymentFactory:

    def __init__(self):
        self._availablePaymentMethods = {
            "bank": BankTransfer,
            "cheque": Cheque,
            "wallet": DigitalWallet
        }

    def createPaymentMethod(self, method: str):
        return self._availablePaymentMethods[method]()