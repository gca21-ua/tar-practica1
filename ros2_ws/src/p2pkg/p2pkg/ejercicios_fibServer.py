import rclpy
from rclpy.action import ActionServer
from rclpy.node import Node
import time
import math

from interfaz.action import EjFibonacci

class FibonacciActionServer(Node):
    def __init__(self):
        super().__init__('fibonacci_action_server')
        self._action_server = ActionServer(
            self,
            EjFibonacci,
            'fibonacci',
            self.execute_callback)

    def execute_callback(self, goal_handle):
        self.get_logger().info('Ejecutando Fibonacci...')
        feedback_msg = EjFibonacci.Feedback()
        sequence = [0, 1]

        for i in range(1, goal_handle.request.orden):
            # Calcular fibonacci
            new_number = sequence[i] + sequence[i-1]
            sequence.append(new_number)

            # Calcular raiz cuadrada de la media
            media = sum(sequence) / len(sequence)
            feedback_msg.media_raiz = math.sqrt(media)
            
            # Enviar feedback
            self.get_logger().info(f'Feedback (Raiz Media): {feedback_msg.media_raiz:.2f}')
            goal_handle.publish_feedback(feedback_msg)
            time.sleep(1.0)

        # Enviar resultado
        goal_handle.succeed()
        result = EjFibonacci.Result()
        result.secuencia_final = sequence
        return result

def main(args=None):
    rclpy.init(args=args)
    node = FibonacciActionServer()
    rclpy.spin(node)
