import rclpy
from rclpy.node import Node
from interfaz.msg import Ej2Mensaje

class NodoSubEjercicio2(Node):
    def __init__(self):
        super().__init__('nodosub_ejercicio2')
        self.subscription = self.create_subscription(
            Ej2Mensaje, '/topic_ejercicio2', self.listener_callback, 10)

    def listener_callback(self, msg):
        self.get_logger().info(
            f'Recibido -> Fecha: {msg.fecha}, Num: {msg.numero}, x: {msg.posicion.position.x:.2f}, w: {msg.posicion.orientation.w:.2f}'
        )

def main(args=None):
    rclpy.init(args=args)
    node = NodoSubEjercicio2()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
