from abc import abstractmethod, ABC

class iFacade(ABC):

    @abstractmethod
    def execute(self):
        pass

