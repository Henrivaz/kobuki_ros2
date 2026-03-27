"""Launch wrapper to include the Nav2 bringup launch with our params file."""
import os

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    bringup_dir = get_package_share_directory('nav2_bringup')
    default_launch = os.path.join(bringup_dir, 'launch', 'bringup_launch.py')

    my_params = os.path.join(get_package_share_directory('kobuki_nav2'), 'params', 'nav2_params.yaml')

    return LaunchDescription([
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(default_launch),
            launch_arguments={'params_file': my_params}.items()
        )
    ])
