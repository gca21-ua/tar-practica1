import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node
from std_msgs.msg import String
from interfaz.action import EjFibonacci

class FibonacciActionClient(Node):
    def __init__(self):
        super().__init__('fibonacci_action_client')
        # Parametro de entrada por defecto
        self.declare_parameter('orden_fib', 10)
        
        self._action_client = ActionClient(self, EjFibonacci, 'fibonacci')
        # Publisher para el estado
        self.status_pub = self.create_publisher(String, '/estado_accion', 10)
        self.timer = self.create_timer(0.5, self.timer_callback)
        self.en_proceso = False

    def timer_callback(self):
        if self.en_proceso:
            msg = String()
            msg.data = 'en proceso'
            self.status_pub.publish(msg)

    def send_goal(self):
        self.get_logger().info('Esperando al servidor...')
        self._action_client.wait_for_server()

        goal_msg = EjFibonacci.Goal()
        goal_msg.orden = self.get_parameter('orden_fib').get_parameter_value().integer_value

        self.get_logger().info(f'Enviando objetivo: {goal_msg.orden}')
        self.en_proceso = True
        
        self._send_goal_future = self._action_client.send_goal_async(
            goal_msg, feedback_callback=self.feedback_callback)
        self._send_goal_future.add_done_callback(self.goal_response_callback)
    
    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Objetivo rechazado')
            return
        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.get_result_callback)

    def feedback_callback(self, feedback_msg):
        val = feedback_msg.feedback.media_raiz
        self.get_logger().info(f'Feedback recibido: {val:.2f}')

    def get_result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'Resultado Final: {result.secuencia_final}')
        self.en_proceso = False
        rclpy.shutdown()

def main(args=None):
    rclpy.init(args=args)
    action_client = FibonacciActionClient()
    action_client.send_goal()
    rclpy.spin(action_client)
