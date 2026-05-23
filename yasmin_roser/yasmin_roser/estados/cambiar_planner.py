# estados/cambiar_planner_estado.py
from yasmin import State
from yasmin.blackboard import Blackboard
from yasmin_roser.utils.planner import ChangePlanner
import rclpy

class CambiarPlanner(State):
    def __init__(self, planner_name: str) -> None:
        super().__init__(outcomes=["succeeded", "aborted"])
        self.planner_name = planner_name

    def execute(self, blackboard: Blackboard) -> str:
        try:
            blackboard.planner_client.set_planner(self.planner_name)
            return "succeeded"
        except Exception as e:
            node.get_logger().info(f"Error al cambiar el planificador: {e}")
            return "aborted"
