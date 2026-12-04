from abstracts import *
from subsystems import EventCatalog, TicketInventory, PaymentSystem, TicketValidation, NotificationSystem
from facades import TicketPurchaseFacade, EventCheckInFacade

class iFacadeFactory(ABC):
    
    _inventory = TicketInventory()

    @abstractmethod
    def createFacade(self) -> iFacade:
        pass

class TicketPurchaseFactory(iFacadeFactory):

    def createFacade(self) -> iFacade:

        catalog = EventCatalog()
        payment = PaymentSystem()

        return TicketPurchaseFacade(
            catalog,
            self._inventory,
            payment
        )

class EventCheckInFactory(iFacadeFactory):

    def createFacade(self) -> iFacade:

        validation = TicketValidation()
        notification = NotificationSystem()

        return EventCheckInFacade(
            self._inventory,
            validation,
            notification
        )