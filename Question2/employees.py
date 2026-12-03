from abstractEmployee import *

class HourlyEmployee(iEmployee):

    def __init__(self, processor: iPaymentProcessor,
                 hours: float, rate: float):

        super().__init__(processor)

        self._hours = hours
        self._rate = rate

    def calculateSalary(self) -> float:
        return self._hours * self._rate


class SalariedEmployee(iEmployee):

    def __init__(self, processor: iPaymentProcessor,
                 monthlySalary: float):

        super().__init__(processor)

        self._monthlySalary = monthlySalary

    def calculateSalary(self) -> float:
        return self._monthlySalary


class Contractor(iEmployee):

    def __init__(self, processor: iPaymentProcessor,
                deliverables: int, rate: float):

        super().__init__(processor)
        self._deliverables = deliverables
        self._rate = rate

    def calculateSalary(self) -> float:
        return self._deliverables * self._rate