from factories import TicketPurchaseFactory, EventCheckInFactory
class Client:

    def __init__(self):

        self._factories = {
            "1": TicketPurchaseFactory(),
            "2": EventCheckInFactory()
        }

    def run(self):

        while True:

            print("\n1. Purchase Event Ticket")
            print("2. Check In to Event")
            print("0. Exit")

            choice = input("\nSelect an operation: ")

            if choice == "0":
                break

            if choice in self._factories:

                factory = self._factories[choice]
                facade = factory.createFacade()

                facade.execute()

            else:
                print("Invalid selection!")

app = Client()
app.run()