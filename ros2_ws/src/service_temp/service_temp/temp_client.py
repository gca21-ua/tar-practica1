import sys
import rclpy
from rclpy.node import Node
from interfaz.srv import ConvertTemp

class TempClient(Node):
    def __init__(self):
        super().__init__('temp_client_node')
        self.client = self.create_client(ConvertTemp, 'convert_temp')
        
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Esperando al servidor...')

    def send_request(self, val, ctype):
        req = ConvertTemp.Request()
        req.input_temp = float(val)
        req.conversion_type = ctype
        
        self.future = self.client.call_async(req)
        rclpy.spin_until_future_complete(self, self.future)
        return self.future.result()

def main(args=None):
    rclpy.init(args=args)
    client = TempClient()
    result = client.send_request(sys.argv[1], sys.argv[2])
    
    if result:
        print(f"Resultado recibido del servidor: {result.converted_temp:.2f}")
    
    client.destroy_node()
    rclpy.shutdown()
