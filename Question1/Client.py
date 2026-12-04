from Adapters.AccountingAdapter import AccountingAdapter
from Adapters.CreditAuthorizationAdapter import CreditAuthorizationAdapter
from Adapters.TaxCalculatorAdapter import TaxCalculatorAdapter

from Modules.ForecastingModule import ForecastingModule
from Modules.CreditAuthorizationModule import CreditAuthorizationModule
from Modules.AccountingModule import AccountingModule
from Modules.TaxCalculator import TaxCalculator

class Client:

    def run(self):
        tax = TaxCalculatorAdapter(TaxCalculator())

        accounting = AccountingAdapter(AccountingModule())

        credit = CreditAuthorizationAdapter(
            CreditAuthorizationModule()
        )

        forecasting = ForecastingModule()

        forecasting.processData(tax)
        forecasting.processData(accounting)
        forecasting.processData(credit)
