from agent.agent import Agent
from agent.executor import Executor
from agent.control import ControlState
from agent.action import Action
from perception.observer import observe
from perception.camera_detector import camera_selection

import time
class StartAgent:
    def __init__(self, timestamp, target_camera):
        self.agent = Agent(timestamp, target_camera)

    def movement(self, action:Action):
        self.agent.executor.execute_door_action(action)

    def cam_open(self, action:Action):
        self.agent.executor.execute_tablet_action(action)

    def cam_select(self, action:Action):
        self.agent.executor.execute_camera_action(action)

    def shock(self):
        self.agent.executor.execute_shock()

    def get_frame(self):
        return observe().frame

    def selector(self,frame, cam_pos):
        return camera_selection(frame, cam_pos)

def main():
    time.sleep(4)

    num = observe().timestamp
    start = StartAgent(num, 7)

    while True:
        numero = observe()

        if start.agent.night_clock.elapsed(numero.timestamp) >= 25:
            break
        action = start.agent.decide(numero)

        if action:
            if action.kind == "open_tablet":
                start.cam_open(action)
            elif action.kind == "select_camera":
                start.cam_select(action) 
            elif action.kind == "close_tablet":
                start.cam_open(action)
        time.sleep(0.5)

if __name__ == "__main__":
    main()