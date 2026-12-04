from abstracts import iComponent

class Department(iComponent):

    def __init__(self, name: str):
        self._name = name
        self._children: list[iComponent] = []

    def add(self, component: iComponent):
        self._children.append(component)

    def remove(self, component: iComponent):
        self._children.remove(component)

    def getTotalSalary(self) -> float:

        total = 0.0

        for child in self._children:
            total += child.getTotalSalary()

        return total

    def doOperation(self, task: str):

        print(f"Department {self._name}: {task}")

        for child in self._children:
            child.doOperation(task)