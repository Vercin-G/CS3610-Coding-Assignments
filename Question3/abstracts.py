from abc import ABC, abstractmethod


class iComponent(ABC):

    @abstractmethod
    def getTotalSalary(self) -> float:
        pass

    @abstractmethod
    def doOperation(self, task: str):
        pass