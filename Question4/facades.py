from abstracts import iFacade
from subsystems import EventCatalog, TicketInventory, PaymentSystem, TicketValidation, NotificationSystem

class TicketPurchaseFacade(iFacade):

    def __init__(self, catalog: EventCatalog, inventory: TicketInventory, payment: PaymentSystem):

        self._catalog = catalog
        self._inventory = inventory
        self._payment = payment

    def purchaseTicket(self):

        print("\n~~~ Ticket Purchase ~~~\n")

        if not self._catalog.searchEvent():
            print("Event not found!")
            return #Shouldn't happen but guardrails are important

        if not self._inventory.checkAvailability():
            print("No tickets available!")
            return

        self._inventory.reserveTicket()
        self._payment.processPayment()

        print("Ticket Purchase: Successful!")

    def execute(self):
        self.purchaseTicket()

class EventCheckInFacade(iFacade):

    def __init__(self, inventory: TicketInventory, validation: TicketValidation, notification: NotificationSystem):

        self._inventory = inventory
        self._validation = validation
        self._notification = notification

    def checkIn(self):

        print("\n~~~ Event Check-in ~~~\n")

        ticket = self._inventory.retrieveTicket()

        if not self._validation.validateTicket(ticket):
            print("Event Check-in Failed!")
            return

        self._inventory.registerAttendance()
        self._notification.sendConfirmation()

        print("Event Check-in Successful!")

    def execute(self):
        self.checkIn()