from launch import LaunchDescription
from launch_ros.actions import Node, PushRosNamespace
from launch.actions import GroupAction

def generate_launch_description():
    return LaunchDescription([
        # Grupo para los nodos
        GroupAction(
            actions=[
                # Namespace para el grupo
                PushRosNamespace('miGrupo'),
                
                # Nodo pub
                Node(
                    package='p2pkg',
                    executable='nodopub_ejercicio2',
                    name='nodopub_ejercicio2',
                    # Remapear el topic original al nuevo nombre relativo
                    remappings=[
                        ('/topic_ejercicio2', 'topic_ejercicio2')
                    ]
                ),
                
                # Nodo sub
                Node(
                    package='p2pkg',
                    executable='nodosub_ejercicio2',
                    name='nodosub_ejercicio2',
                    remappings=[
                        ('/topic_ejercicio2', 'topic_ejercicio2')
                    ]
                ),
            ]
        )
    ])
