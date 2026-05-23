import rclpy
from rcl_interfaces.srv import SetParameters
from rcl_interfaces.msg import Parameter, ParameterType, ParameterValue
from nav2_simple_commander.robot_navigator import BasicNavigator
from geometry_msgs.msg import PoseStamped
from yasmin_roser.utils.voz import hablar
import time
import yaml
from sensor_msgs.msg import LaserScan

class ChangePlanner:
    def __init__(self, node):
        self.node = node
        self.cli = self.node.create_client(SetParameters, '/planner_server/set_parameters')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.node.get_logger().info('Esperando a que el servicio de set_parameters esté disponible...')

    def set_planner(self, planner_name):
        req = SetParameters.Request()
        param = Parameter()
        param.name = 'planner_id'
        param.value = ParameterValue(type=ParameterType.PARAMETER_STRING, string_value=planner_name)
        req.parameters = [param]

        future = self.cli.call_async(req)
        rclpy.spin_until_future_complete(self.node, future)

        if future.result() is not None:
            self.node.get_logger().info(f'Planificador cambiado a: {planner_name}')
            hablar(f"Planificador cambiado a: {planner_name}.")
        else:
            self.node.get_logger().error('Error al cambiar el planificador')
            hablar("Hubo un error al cambiar el planificador.")