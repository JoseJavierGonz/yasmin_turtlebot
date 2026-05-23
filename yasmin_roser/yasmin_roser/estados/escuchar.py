from yasmin import State
from yasmin.blackboard import Blackboard
from yasmin_roser.utils.voz import escuchar_comando
import rclpy

class Escuchar(State):
    def __init__(self) -> None:
        super().__init__(outcomes=["succeeded", "aborted", "canceled"])

    def execute(self, blackboard: Blackboard) -> str:
        try:
            comando = escuchar_comando()
            if not comando: 
                return "aborted"

            comando = comando.lower().strip()  

            if "destinos" not in blackboard:
                node.get_logger().info("Error: No se encontró 'destinos' en el blackboard")
                return "canceled"

            for destino in blackboard["destinos"]:  
                if destino["nombre"].lower() in comando:
                    blackboard["destino_actual"] = destino  
                    return "succeeded"
            
            
            return "aborted"

        except Exception as e:
            node.get_logger().info(f"Error en Escuchar: {e}")
            return "aborted" 