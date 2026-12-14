from .control import ControlState
from .action import Action
import pydirectinput
class Executor:
    def __init__(self,control_state):
        self.control_state = control_state
        self.keyboard = {'left':'a', 'vent':'w', 'right':'d'}
        self.camera_position = {1:[1318, 893], 2:[1685, 893], 3:[1248, 798],
                                4:[1758, 798], 5:[1500, 740], 6:[1352, 532],
                                7:[1647, 532]}
#-----------двери------------------------------------------------------------------------------------------------------------------
    def door_action(self, action:Action):
        if action.kind == "close_door":
            desired_closed = True
        elif action.kind == "open_door":
            desired_closed = False
        else: raise ValueError(f"wrong door status{action.kind}")
        
        if self.control_state.need_door_toggle(action.target, desired_closed) == True:
            return self.keyboard[action.target]
        else: return None

    def execute_door_action(self, action:Action):
        key = self.door_action(action)
        if key is not None:
            self.press_key(key)
            self.control_state.record_door_toggle(action.target)
            return key
        else: return None 
#-----------двери------------------------------------------------------------------------------------------------------------------

    def press_key(self, key):
        pydirectinput.press(key)
#-----------камеры------------------------------------------------------------------------------------------------------------------

    def laptop_action(self, action:Action):
        if action.kind == "open_tablet":
            desired_open = True
        elif action.kind == "close_tablet":
            desired_open = False
        else: raise ValueError(f"wrong tablet status{action.kind}")

        if self.control_state.need_tablet_toggle(desired_open):
            return "s"
        else: return None

    def execute_tablet_action(self, action:Action):
        key = self.laptop_action(action)
        if key is not None:
            self.press_key(key)
            self.control_state.record_tablet_toggle()
            return key
        else: return None

    def execute_camera_action(self, action:Action):
        if self.control_state.tablet_open == True:
            cam = action.target
            x, y =self.camera_position[cam]
            pydirectinput.click(x,y)
            self.control_state.current_camera = cam
            
        else: return None
#---------камеры-------------------------------------------------------------------------------------------------------------------   

    def execute_shock(self):
        if self.control_state.tablet_open == True:
            self.press_key('e')
        else: return None
