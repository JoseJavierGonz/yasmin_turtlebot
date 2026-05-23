#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from yasmin import StateMachine, Blackboard
from yasmin_viewer import YasminViewerPub
from geometry_msgs.msg import PoseStamped  
from yasmin_roser.utils.navegacion import leer_destinos, lidar_callback
from yasmin_roser.estados import Escuchar, Preguntar, HablarTexto, Navegar
from sensor_msgs.msg import LaserScan

def main():
    
    SUCCEEDED = "succeeded"
    CANCELED = "canceled"
    ABORTED = "aborted"

    rclpy.init()
    node = rclpy.create_node('navegacion_robot')
    
    
    blackboard = Blackboard()
    blackboard["ros_node"] = node
    blackboard["destinos"] = leer_destinos("positions.yaml")
    
    
    initial_pose = PoseStamped()
    initial_pose.header.frame_id = "map"
    initial_pose.pose.position.x = -1.98
    initial_pose.pose.position.y = -0.50
    initial_pose.pose.orientation.w = 1.0
    blackboard["initial_pose"] = initial_pose  


    if not blackboard["destinos"]:
        node.get_logger().error("¡No hay destinos configurados!")
        rclpy.shutdown()
        return

    sm = StateMachine(outcomes=["outcome4"])


    sm.add_state(
        "INICIAR",
        HablarTexto("Dime un destino al que navegar"),
        transitions={
            SUCCEEDED: "ESCUCHAR_DESTINO",
            CANCELED: "outcome4",
        },
    )

    sm.add_state(
        "ESCUCHAR_DESTINO",
        Escuchar(),
        transitions={
            SUCCEEDED: "NAVEGAR",
            ABORTED: "outcome4",
            CANCELED: "outcome4",
        },
    )

    sm.add_state(
        "NAVEGAR",
        Navegar(),  
        transitions={
            SUCCEEDED: "PREGUNTAR_CONTINUAR",
            ABORTED: "outcome4",
            CANCELED: "outcome4",
        },
    )

    sm.add_state(
        "PREGUNTAR_CONTINUAR",
        Preguntar(),
        transitions={
            SUCCEEDED: "ESCUCHAR_DESTINO",
            CANCELED: "outcome4",
            ABORTED: "outcome4",
        },
    )


    YasminViewerPub("NAVEGACION_DIRIGIDA", sm)


    try:
        outcome = sm(blackboard)
        node.get_logger().info(f"Resultado final: {outcome}")
    except KeyboardInterrupt:
        node.get_logger().warn("Interrumpido por usuario")
    finally:
        rclpy.shutdown()

if __name__ == "__main__":
    main()