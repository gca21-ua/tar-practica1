import rclpy
from rclpy.node import Node
from interfaz.msg import Ej2Mensaje
from datetime import date
from random import random

class NodoPubEjercicio2(Node):
    def __init__(self):
        super().__init__('nodopub_ejercicio2')
        self.declare_parameter('mi_numero', 5)
        self.publisher_ = self.create_publisher(Ej2Mensaje, '/topic_ejercicio2', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        msg = Ej2Mensaje()
        msg.numero = self.get_parameter('mi_numero').get_parameter_value().integer_value
        msg.fecha = str(date.today())
        
        msg.posicion.position.x = random()
        msg.posicion.orientation.w = random()
        msg.posicion.position.y = random()
        msg.posicion.position.z = random()
        
        self.publisher_.publish(msg)
        self.get_logger().info(f'Enviando -> Fecha: {msg.fecha}, Num: {msg.numero}, x: {msg.posicion.position.x:.2f}, w: {msg.posicion.orientation.w:.2f}')

def main(args=None):
    rclpy.init(args=args)
    node = NodoPubEjercicio2()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
