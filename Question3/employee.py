from abstracts import iComponent

class Employee(iComponent):

    def __init__(self, name: str, salary: float):
        self._name = name
        self._salary = salary

    def getTotalSalary(self) -> float:
        return self._salary

    def doOperation(self, task: str):
        print(f"{self._name} is performing: {task}")