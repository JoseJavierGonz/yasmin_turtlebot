from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='yasmin_roser',
            executable='navigation_yasmin',
            name='yasmin_navigation',
            output='screen'
        )
    ])
