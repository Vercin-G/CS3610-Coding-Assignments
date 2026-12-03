from paymentFactory import PaymentFactory
from employees import SalariedEmployee, HourlyEmployee, Contractor

class App:

    def __init__(self):

        factory = PaymentFactory()

        self.AvalPaymentMethods = {
            "bank": factory.createPaymentMethod("bank"),
            "cheque": factory.createPaymentMethod("cheque"),
            "wallet": factory.createPaymentMethod("wallet")
        }

        self._employees = [
            SalariedEmployee(
                self.AvalPaymentMethods["bank"], 5000
            ),

            HourlyEmployee(
                self.AvalPaymentMethods["cheque"], 40, 25
            ),

            Contractor(
                self.AvalPaymentMethods["wallet"], 3, 750
            )
        ]

    def run(self):

        for employee in self._employees:
            employee.processPayment()

app = App()
app.run()