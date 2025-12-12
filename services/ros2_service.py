import time
from typing import Tuple, Optional

from .ros_base import ROSServiceBase

class ROS2Service(ROSServiceBase):
    
    def __init__(self):
        self.node = None
        self.client = None
        self.goal_handle = None
        self.node_initialized = False
        self._import_modules()
    
    def _import_modules(self):
        try:
            global rclpy, Node, ActionClient, NavigateToPose, PoseStamped
            import rclpy
            from rclpy.node import Node
            from rclpy.action import ActionClient
            from nav2_msgs.action import NavigateToPose
            from geometry_msgs.msg import PoseStamped
        except ImportError as e:
            raise ImportError(
                f"ROS2 packages not found. Please install ROS2 dependencies: {e}"
            )
    
    def initialize_node(self, node_name: str):
        if not self.node_initialized:
            rclpy.init()
            self.node = Node(node_name)
            self.client = ActionClient(self.node, NavigateToPose, 'navigate_to_pose')
            self.node_initialized = True
    
    def send_goal(self, location: Tuple[float, float, float, float]) -> int:
        if not self.client:
            return 9
        
        self.wait_for_server()
        
        goal_msg = NavigateToPose.Goal()
        goal_msg.pose = PoseStamped()
        goal_msg.pose.header.frame_id = 'map'
        goal_msg.pose.header.stamp = self.node.get_clock().now().to_msg()
        goal_msg.pose.pose.position.x = location[0]
        goal_msg.pose.pose.position.y = location[1]
        goal_msg.pose.pose.position.z = 0.0
        goal_msg.pose.pose.orientation.z = location[2]
        goal_msg.pose.pose.orientation.w = location[3]
        
        send_goal_future = self.client.send_goal_async(goal_msg)
        rclpy.spin_until_future_complete(self.node, send_goal_future)
        
        self.goal_handle = send_goal_future.result()
        
        if not self.goal_handle.accepted:
            return 5
        
        time.sleep(3)
        return 1
    
    def get_state(self) -> Optional[Tuple[int, int]]:
        if self.goal_handle:
            status = self.goal_handle.status
            state_mapping = {
                0: 0,
                1: 1,
                2: 2,
                3: 3,
                4: 4,
                5: 5,
            }
            return (state_mapping.get(status, 9), 7)
        return None
    
    def cancel_all_goals(self):
        if self.goal_handle:
            cancel_future = self.goal_handle.cancel_goal_async()
            rclpy.spin_until_future_complete(self.node, cancel_future)
    
    def wait_for_server(self):
        if self.client:
            self.client.wait_for_server()
