"""Combined bringup: kobuki driver + SLAM + optional Nav2 (Humble-friendly)."""
import os

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, GroupAction, TimerAction
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    pkg_kobuki = get_package_share_directory('kobuki_node')
    pkg_local = get_package_share_directory('kobuki_nav2')
    pkg_desc = get_package_share_directory('kobuki_description')

    kobuki_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(pkg_kobuki, 'launch', 'kobuki_node-launch.py'))
    )

    # Optionally start the lidar node (urg_node2) to publish /scan
    urg_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(get_package_share_directory('urg_node2'), 'launch', 'urg_node2.launch.py'))
    )

    # Delay mapping slightly to allow driver and lidar to come up
    mapping_launch = TimerAction(
        period=3.0,
        actions=[IncludeLaunchDescription(PythonLaunchDescriptionSource(os.path.join(pkg_local, 'launch', 'mapping_launch.py')))]
    )

    nav2_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(pkg_local, 'launch', 'nav2_bringup_launch.py')),
        condition=IfCondition(LaunchConfiguration('start_nav2'))
    )

    ld = LaunchDescription()
    ld.add_action(DeclareLaunchArgument('start_nav2', default_value='false', description='Whether to start nav2 bringup'))
    ld.add_action(DeclareLaunchArgument('start_lidar', default_value='true', description='Whether to start the lidar node (urg_node2)'))
    ld.add_action(DeclareLaunchArgument('publish_static_base_link', default_value='true', description='Publish static transform base_footprint->base_link if robot_state_publisher missing'))

    # Start driver, robot_description, and optionally the lidar, then mapping (delayed)
    ld.add_action(kobuki_launch)

    # publish robot_description (urdf/xacro -> robot_state_publisher)
    ld.add_action(IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(pkg_desc, 'launch', 'robot_description.launch.py'))
    ))

    # start lidar (urg_node2)
    ld.add_action(IncludeLaunchDescription(PythonLaunchDescriptionSource(os.path.join(get_package_share_directory('urg_node2'), 'launch', 'urg_node2.launch.py'))))

    # start mapping after short delay
    ld.add_action(mapping_launch)
    ld.add_action(nav2_launch)

    # Fallback: publish static transform between base_footprint and base_link
    static_tf_node = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        name='static_base_footprint_to_base_link',
        arguments=['0','0','0.0102','0','0','0','base_footprint','base_link'],
        output='screen',
        condition=IfCondition(LaunchConfiguration('publish_static_base_link'))
    )
    ld.add_action(static_tf_node)

    return ld
