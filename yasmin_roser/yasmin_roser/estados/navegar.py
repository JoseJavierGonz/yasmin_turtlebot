
from nav2_msgs.action import NavigateToPose
from yasmin_ros import ActionState
from yasmin.blackboard import Blackboard
from geometry_msgs.msg import PoseStamped
from yasmin import CbState
import rclpy

class NavegarActionState(ActionState):
    def __init__(self):
        super().__init__(
            NavigateToPose,                   
            "navigate_to_pose",                
            self.create_goal_handler,          
            ["succeeded", "aborted", "canceled"],
            self.result_handler,          
            self.feedback_handler,          
        )

    def create_goal_handler(self, blackboard: Blackboard) -> NavigateToPose.Goal:
        goal = NavigateToPose.Goal()
        destino = blackboard["destino_actual"]
        

        pose = PoseStamped()
        pose.header.frame_id = "map"
        pose.header.stamp = blackboard["ros_node"].get_clock().now().to_msg()
        pose.pose.position.x = float(destino["posicion"]["x"])
        pose.pose.position.y = float(destino["posicion"]["y"])
        pose.pose.orientation.w = float(destino["orientacion"]["w"])
        
        goal.pose = pose
        return goal

    def result_handler(self, blackboard: Blackboard, result: NavigateToPose.Result) -> None:
        return "succeeded"
    
    def feedback_handler(self, blackboard: Blackboard, feedback: NavigateToPose.Feedback) -> None:
        node = blackboard["ros_node"]
        distancia_restante = feedback.distance_remaining
        tiempo_transcurrido = feedback.navigation_time.sec

        node.get_logger().info(f"Distancia restante: {distancia_restante:.2f} m"
                                f"Tiempo transcurrido: {tiempo_transcurrido}s",
                                throttle_duration_sec=10)
        