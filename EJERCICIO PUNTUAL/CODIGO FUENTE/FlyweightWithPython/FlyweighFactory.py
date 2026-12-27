import abc
from typing import Dict, Any, List
from FlyweightIntr import FlyweightIntr


# 2. Flyweight Factory (Singleton) - Replicando FlyweightFactory.java
class FlyweightFactory:
    """
    Fábrica Flyweight (Singleton). Gestiona y comparte las instancias Flyweight.
    """
    _instance: 'FlyweightFactory' = None
    
    # El mapa para almacenar y reutilizar los Flyweights
    _lst_flyweight: Dict[str, FlyweightIntr]

    class Flyweight(FlyweightIntr):
        """
        Clase Flyweight interna. Contiene el estado intrínseco (compartido) de la facultad.
        """
        def __init__(self, faculty: str):
            """
            Constructor del Flyweight. Inicializa los datos intrínsecos de la facultad.
            Los valores están 'hardcodeados' por simplicidad, como en el código Java.
            """
            # Estado Intrínseco
            self._name_fac: str = ""
            self._locality: str = ""
            self._address: str = ""
            self._neighbourhood: str = ""
            self._coordinates: str = ""
            
            self._set_values(faculty)

        def _set_values(self, faculty: str) -> None:
            """
            Configura los valores intrínsecos basándose en la clave de la facultad.
            """
            if faculty == "Tech":
                self._name_fac = "Technological Faculty"
                self._locality = "Ciudad Bolívar"
                self._address = "Av. Villavicencio"
                self._neighbourhood = "Candelaria"
                self._coordinates = "South"
            elif faculty == "Env":
                self._name_fac = "Environmental Faculty"
                self._locality = "La Candelaria"
                self._address = "Av Circunvalar"
                self._neighbourhood = "La Candelaria"
                self._coordinates = "East"
            elif faculty == "Eng":
                self._name_fac = "Engineering Faculty"
                self._locality = "Teusaquillo"
                self._address = "Cra. Séptima Cl. 40"
                self._neighbourhood = "Palermo"
                self._coordinates = "West-North"
            elif faculty == "Arts":
                self._name_fac = "Arts Faculty"
                self._locality = "Mártires"
                self._address = "Cra. 13 Cl. 14"
                self._neighbourhood = "Mártires"
                self._coordinates = "Center"
            else:
                # Opcional: manejar facultades no mapeadas
                print(f"Advertencia: Facultad '{faculty}' no reconocida. Usando valores predeterminados.")


        # Implementación de los métodos de la interfaz
        def get_locality(self) -> str:
            return self._locality
        
        def get_address(self) -> str:
            return self._address

        def get_neighbourhood(self) -> str:
            return self._neighbourhood
        
        def get_name_fac(self) -> str:
            return self._name_fac
        
        def get_coordinates(self) -> str:
            return self._coordinates

        def print_info(self, name: str, code: str) -> None:
            """
            Método de operación que utiliza tanto el estado intrínseco como el extrínseco.
            """
            print("The Universidad Distrital's students are: ")
            print(f"Student name and lastname: {name}")
            print(f"Student code: {code}")
            print(f"Faculty: {self.get_name_fac()}") 
            print(f"Locality: {self.get_locality()}")
            print(f"Address: {self.get_address()}") 
            print(f"Neighbourhood: {self.get_neighbourhood()}")
            print(f"Coordinates: {self.get_coordinates()}")
            print("----------------")
    
    # Implementación del Singleton en Python
    def __new__(cls):
        """Garantiza una única instancia de la fábrica."""
        if cls._instance is None:
            cls._instance = super(FlyweightFactory, cls).__new__(cls)
            cls._instance._lst_flyweight = {}
        return cls._instance

    @classmethod
    def get_instance(cls) -> 'FlyweightFactory':
        """Método estático para obtener la única instancia de la fábrica."""
        if cls._instance is None:
            # Llama a __new__ para crear la instancia la primera vez
            cls._instance = cls()
        return cls._instance

    def get_flyweight(self, faculty: str) -> FlyweightIntr:
        """
        Devuelve un Flyweight existente o crea uno nuevo si no existe.
        La sincronización (presente en Java) se omite, pero se podría agregar
        con `threading.Lock` para entornos multihilo.
        """
        if faculty not in self._lst_flyweight:
            # Crear y almacenar un nuevo Flyweight si no existe
            fw = self.Flyweight(faculty)
            self._lst_flyweight[faculty] = fw
            return fw
        else:
            # Devolver el Flyweight ya existente
            return self._lst_flyweight[faculty]