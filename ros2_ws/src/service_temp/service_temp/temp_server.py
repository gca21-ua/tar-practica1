import rclpy
from rclpy.node import Node
from interfaz.srv import ConvertTemp

class TempServer(Node):
    def __init__(self):
        super().__init__('temp_server_node')
        self.srv = self.create_service(ConvertTemp, 'convert_temp', self.handle_conversion)
        self.get_logger().info("Servidor de Temperatura listo.")

    def handle_conversion(self, request, response):
        temp = request.input_temp
        ctype = request.conversion_type
        
        if ctype == 'Cel_to_Far':
            response.converted_temp = (temp * 9/5) + 32
            self.get_logger().info(f'Convirtiendo {temp}C a F')
        elif ctype == 'Far_to_Cel':
            response.converted_temp = (temp - 32) * 5/9
            self.get_logger().info(f'Convirtiendo {temp}F a C')
        else:
            self.get_logger().error(f'Tipo de conversion "{ctype}" no reconocido')
        
        return response

def main(args=None):
    rclpy.init(args=args)
    node = TempServer()
    rclpy.spin(node)
    rclpy.shutdown()
