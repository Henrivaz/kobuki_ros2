"""Launch file to run slam_toolbox for online mapping."""
import os

from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
from launch.actions import ExecuteProcess, DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch.conditions import IfCondition


def generate_launch_description():
    pkg_share = get_package_share_directory('kobuki_nav2')
    slam_params = os.path.join(pkg_share, 'params', 'slam_toolbox.yaml')

    slam_node = Node(
        package='slam_toolbox',
        executable='sync_slam_toolbox_node',
        name='slam_toolbox',
        output='screen',
        parameters=[slam_params]
    )

    # Launch RViz2 to visualize the map while mapping. User can close if not needed.
    rviz_node = ExecuteProcess(
        cmd=['rviz2'],
        output='screen'
    )

    static_tf = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        name='static_base_link_to_laser',
        output='screen',
        arguments=['0', '0', '0', '0', '0', '0', 'base_link', 'laser'],
        condition=IfCondition(LaunchConfiguration('publish_static_laser'))
    )

    return LaunchDescription([
        DeclareLaunchArgument('publish_static_laser', default_value='true', description='Publish static TF base_link->laser'),
        slam_node,
        rviz_node,
        static_tf
    ])
