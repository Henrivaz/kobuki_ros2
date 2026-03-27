import os

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, Command, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch_ros.parameter_descriptions import ParameterValue
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    urg_pkg = get_package_share_directory('urg_node2')
    kobuki_desc_pkg = get_package_share_directory('kobuki_description')

    urg_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(urg_pkg, 'launch', 'urg_node2.launch.py')
        ),
        launch_arguments={
            # ajuste conforme seu urg_node2 launch suporta
            'frame_id': LaunchConfiguration('laser_frame'),
            'serial_port': LaunchConfiguration('serial_port'),
        }.items()
    )

    urdf_default = PathJoinSubstitution(
        [FindPackageShare('kobuki_description'), 'urdf', 'kobuki_standalone.urdf.xacro']
    )

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{
            'use_sim_time': LaunchConfiguration('use_sim_time'),
            'robot_description': ParameterValue(
                Command(['xacro ', LaunchConfiguration('urdf')]),
                value_type=str
            ),
        }]
    )

    rviz = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen'
    )

    return LaunchDescription([
        DeclareLaunchArgument('use_sim_time', default_value='false'),
        DeclareLaunchArgument('urdf', default_value=urdf_default),
        DeclareLaunchArgument('laser_frame', default_value='laser'),
        DeclareLaunchArgument('serial_port', default_value='/dev/ttyACM0'),

        robot_state_publisher,
        urg_launch,
        rviz,
    ])