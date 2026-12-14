from PIL.Image import Image

def camera_selection(frame, cam_position):
    r,g,b = frame.getpixel(cam_position)
    if r >= 50 and r >=1.15*g and g>=1.3*b:
        return True
    return False

def detect_warning(frame):
    count = 0 
    use_frame= frame.crop((244,200,320,276))
    pixels = use_frame.get_flattened_data()
    
    for r,g,b in pixels:
        if r>= 180 and g<=80 and b <=80:
            count +=1

    return count