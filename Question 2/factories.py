from foods import *
from abc import ABC, abstractmethod

class ProductFactory(ABC):

    @abstractmethod
    def createBurger(self, p, c, d) -> Burger:
        pass

    @abstractmethod
    def createPizza(self, p, c, s, d) -> Pizza:
        pass

class NonVegProductFactory(ProductFactory):
    def createBurger(self, p, c, d) -> NonVegBurger:
        return NonVegBurger(p, c, d)

    def createPizza(self, p, c, s, d) -> NonVegPizza:
        return NonVegPizza(p, c, s, d)

    def createNoodles(self, p, c, d) -> NonVegNoodles:
        return NonVegNoodles(p, c, d)

    def createCutlet(self, p, c, d) -> NonVegCutlet:
        return NonVegCutlet(p, c, d)

class VegProductFactory(ProductFactory):
    def createBurger(self, p, c, d) -> VegBurger:
        return VegBurger(p, c, d)

    def createPizza(self, p, c, s, d) -> VegPizza:
        return VegPizza(p, c, s, d)

    def createNoodles(self, p, c, d) -> VegNoodles:
        return VegNoodles(p, c, d)
