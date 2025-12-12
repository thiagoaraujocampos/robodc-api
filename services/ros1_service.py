import time
from typing import Tuple, Optional

from .ros_base import ROSServiceBase

class ROS1Service(ROSServiceBase):
    
    def __init__(self):
        self.client = None
        self.node_initialized = False
        self._import_modules()
    
    def _import_modules(self):
        try:
            global rospy, actionlib, MoveBaseAction, MoveBaseGoal
            import rospy
            import actionlib
            from move_base_msgs.msg import MoveBaseAction, MoveBaseGoal
        except ImportError as e:
            raise ImportError(
                f"ROS1 packages not found. Please install ROS1 dependencies: {e}"
            )
    
    def initialize_node(self, node_name: str):
        if not self.node_initialized:
            rospy.init_node(node_name, anonymous=True, log_level=rospy.DEBUG, disable_signals=True)
            self.node_initialized = True
    
    def send_goal(self, location: Tuple[float, float, float, float]) -> int:
        self.client = actionlib.SimpleActionClient('move_base', MoveBaseAction)
        self.client.wait_for_server()
        
        goal = MoveBaseGoal()
        goal.target_pose.header.frame_id = "map"
        goal.target_pose.header.stamp = rospy.Time.now()
        goal.target_pose.pose.position.x = location[0]
        goal.target_pose.pose.position.y = location[1]
        goal.target_pose.pose.orientation.z = location[2]
        goal.target_pose.pose.orientation.w = location[3]
        
        self.client.send_goal(goal)
        time.sleep(3)
        
        return self.client.get_state()
    
    def get_state(self) -> Optional[Tuple[int, int]]:
        if self.client:
            return (self.client.get_state(), self.client.gh.get_comm_state())
        return None
    
    def cancel_all_goals(self):
        if self.client:
            self.client.cancel_all_goals()
    
    def wait_for_server(self):
        if self.client:
            self.client.wait_for_server()
