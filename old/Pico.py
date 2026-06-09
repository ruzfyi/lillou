import time
import sys
import select

# Set up a polling object to listen to the USB input (stdin)
usb_listener = select.poll()
usb_listener.register(sys.stdin, select.POLLIN)

def check_for_pi_signal():
    """Checks if the Pi has sent a message over USB."""
    # The '0' means it won't pause the code; it just takes a quick peek
    if usb_listener.poll(0):
        # Read the incoming line
        incoming = sys.stdin.readline().strip()
        return incoming
    return None

while True:
    # 1. DO YOUR INITIAL ROUTINE
    print("Pico: Doing my hardware routine...")
    time.sleep(2) # Simulating work
    
    # 2. SEND THE SIGNAL TO THE PI
    # This is the exact word the Pi is looking for
    print("RUN_SCRIPT") 
    
    # 3. WAIT FOR THE PI TO FINISH
    waiting = True
    while waiting:
        # Constantly check the USB input for the 'DONE' signal
        response = check_for_pi_signal()
        
        if response == "DONE":
            # Break out of the waiting loop!
            waiting = False
        
        # A tiny sleep to prevent the loop from maxing out the CPU
        time.sleep(0.1) 
        
    # 4. CONTINUE WITH THE ROUTINE
    print("Pico: Pi finished! Continuing my routine...")
    time.sleep(2) # Simulating more work