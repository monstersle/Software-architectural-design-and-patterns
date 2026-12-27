import abc
from typing import Dict, Any, List


# 1. Flyweight Interface (FlyweightIntr)
# En Python, una clase abstracta se utiliza para definir una "interfaz"
class FlyweightIntr(abc.ABC):
    """
    Define la interfaz para los objetos Flyweight (datos intrínsecos de la facultad).
    """
    @abc.abstractmethod
    def get_name_fac(self) -> str:
        pass

    @abc.abstractmethod
    def get_locality(self) -> str:
        pass

    @abc.abstractmethod
    def get_address(self) -> str:
        pass

    @abc.abstractmethod
    def get_neighbourhood(self) -> str:
        pass

    @abc.abstractmethod
    def get_coordinates(self) -> str:
        pass

    @abc.abstractmethod
    def print_info(self, name: str, code: str) -> None:
        """
        Muestra la información combinada del Flyweight (intrínseco)
        y el contexto extrínseco (estudiante).
        """
        pass