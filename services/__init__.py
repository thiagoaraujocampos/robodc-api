from ..config import settings, ROSVersion
from .ros_base import ROSServiceBase

def get_ros_service() -> ROSServiceBase:
    if settings.ROS_VERSION == ROSVersion.ROS1:
        from .ros1_service import ROS1Service
        return ROS1Service()
    else:
        from .ros2_service import ROS2Service
        return ROS2Service()

ros_service = get_ros_service()
