from .control import ControlState
from .night_clock import NightClock
from .executor import Executor
from .action import Action
from perception.camera_detector import camera_selection
class Agent:
    def __init__(self,start_timestamp, target_camera):
        self.start_timestamp = start_timestamp
        self.control_state = ControlState()
        self.night_clock = NightClock(start_timestamp)
        self.executor = Executor(self.control_state)
        self.target_camera = target_camera
        self.last_confirmed_at = start_timestamp

    def decide(self, observation):
        time_from_start = observation.timestamp - self.last_confirmed_at
        if time_from_start < 2: 
            return None
        else:
            if self.control_state.tablet_open:

                if self.control_state.current_camera == self.target_camera:
                    if camera_selection(observation.frame, self.executor.camera_position[self.target_camera]):
                        self.last_confirmed_at = observation.timestamp
                        return Action("close_tablet", None)
                    else: return None
                
                return Action("select_camera", self.target_camera)
            
            else: return Action("open_tablet", None)
