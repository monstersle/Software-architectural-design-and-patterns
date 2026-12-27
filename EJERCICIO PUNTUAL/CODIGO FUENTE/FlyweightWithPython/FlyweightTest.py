import abc
from typing import Dict, Any, List
from FlyweightIntr import FlyweightIntr
from FlyweighFactory import FlyweightFactory

# 3. Clase de Prueba (FlyweightTest) - Replicando FlyweightTest.java
class FlyweightTest:
    """
    Clase principal para ejecutar la demostración del patrón Flyweight.
    """
    @staticmethod
    def initialize() -> List[str]:
        """
        Inicializa la lista de estudiantes con datos hardcodeados.
        Formato: "Nombre,Código,Facultad"
        """
        v = []
        v.append("Luis Torres,2020010004,Eng")
        v.append("Juana Lesmes,2020010003,Tech")
        v.append("Pacho Lazo,2020010012,Env")
        v.append("Luisa Gamez,2020010023,Arts")
        v.append("Carla Ants,2020010018,Arts")
        v.append("Mario Antolinez,2020010045,Env")
        v.append("Liz Pardo,2020010323,Eng")
        v.append("Pedro Pardo,2020010345,Eng")
        v.append("Oscar Ortiz,2020010278,Arts")
        v.append("Luis Garduan,2020010009,Tech")
        v.append("Conchita Cardona,2020010346,Eng")
        v.append("Esperanza Tarde,2020010034,Arts")
        return v

    @staticmethod
    def main():
        """
        Función principal que simula la ejecución.
        """
        emp_list = FlyweightTest.initialize()
        # Obtener la única instancia de la fábrica Flyweight
        factory = FlyweightFactory.get_instance()

        for s in emp_list:
            # Separar los datos del estudiante (extrínsecos) y la facultad (clave)
            parts = s.split(',')
            if len(parts) == 3:
                name = parts[0]
                code = parts[1]
                faculty = parts[2]

                # Obtener/crear el Flyweight basado en la facultad
                flyweight = factory.get_flyweight(faculty)
                
                # Asociar el Flyweight con los datos extrínsecos y operar
                flyweight.print_info(name, code)
            else:
                print(f"Error al procesar la línea de datos: {s}")


# Bloque de ejecución principal
if __name__ == "__main__":
    FlyweightTest.main()