from abc import ABC , abstractclassmethod
class Person(ABC):

    @abstractclassmethod
    def display(self):
        pass 