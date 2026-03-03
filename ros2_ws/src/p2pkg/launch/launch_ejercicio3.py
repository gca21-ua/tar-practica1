from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    # Argumento por linea de comandos
    argumento_terminal = DeclareLaunchArgument(
        'mi_numero',
        default_value='7',
        description='Valor para el nodo'
    )

    return LaunchDescription([
        argumento_terminal,
        Node(
            package='p2pkg',
            executable='nodopub_ejercicio2',
            name='nodopub_ejercicio2',
            parameters=[{
                'mi_numero': LaunchConfiguration('mi_numero')
            }]
        ),
        Node(
            package='p2pkg',
            executable='nodosub_ejercicio2',
            name='nodosub_ejercicio2'
        )
    ])
