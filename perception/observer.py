from .observation import Observation
import time
from PIL import ImageGrab

def observe(): 
    return Observation(timestamp = time.monotonic(), frame = ImageGrab.grab(), audio = None)
