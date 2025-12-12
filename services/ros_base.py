from abc import ABC, abstractmethod
from typing import Tuple, Optional

class ROSServiceBase(ABC):
    
    @abstractmethod
    def initialize_node(self, node_name: str):
        pass
    
    @abstractmethod
    def send_goal(self, location: Tuple[float, float, float, float]) -> int:
        pass
    
    @abstractmethod
    def get_state(self) -> Optional[Tuple[int, int]]:
        pass
    
    @abstractmethod
    def cancel_all_goals(self):
        pass
    
    @abstractmethod
    def wait_for_server(self):
        pass
