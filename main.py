import Servo_driver as Servo
from LCD_driver import LCD
from ESP32_driver import ESP32
from Keypad_driver import Keypad
import time, serial

display = LCD(addr=0x3F) # LCD init
esp = ESP32(port='/dev/ttyUSB0') # comm with esp
pico = serial.Serial('/dev/ttyACM0', 115200, timeout=1) # comm with pico
keypad = Keypad() # keypad init

colors = [] # list for the colors

"""
The supposed order for the colors is 1 -> 4 -> 2 -> 3
"""

def send_command(cmd):
    pico.write((cmd+'\n').encode('utf-8'))
    line = pico.readline().decode('utf-8').rstrip()
    return line

def pico_msg():
    line = pico.readline().decode('utf-8').rstrip()
    return line

display.clear()
# check ESP
display.message("CHECK ESP", line=1)

# attempt connection to ESP
if (esp.connect()):
    display.message("GOOD", line=2)
    time.sleep(0.5)
else:
    while True: # hang if ESP didn't connect
        display.message("ESP NO CONN", line=1)

# reset keypad completely
display.clear()
display.message("CHECK ACTS", line=1)
Keypad.full_reset()
display.message("RESET", line=2)
time.sleep(0.5)

display.clear()

# check pico connection and set it
display.message("CHECK PICO", line=1)
response = send_command("SYS_CHECK")
if response is "ACK: ALL_GOOD":
    display.message("GOOD", line=2)
    time.sleep(0.5)
else:
    while True: # hang if PICO is getting a bad response
        display.message("SMTH WENT WRONG", line=2)

display.clear()

# tell pico we are ready
display.message("PI: READY", line=1)
display.message("PICO: READY", line=2)

# listen for pico to send out a STARTED signal
while response is not "STARTED":
    response = pico_msg()

display.clear()
display.message("STARTING", line=1)

"""
PICO is moving to Minibot launch point
"""

while response is not "RELEASE":
    response = pico_msg()
display.message("RELEASING MINIBOT", line=2)

Servo.release(2)
Servo.release_detach()

display.clear()

"""
PICO IS PERFORMING BUTTON

Wait for PICO to say that we are ready to photo the light

PICO should msg when it is performing the last button press to make up for the difference in warmup time for the ESP
"""

display.message("MOVING TO BUTTON", line=1)

while response is not "COLOR_1_READY":
    response = pico_msg()

color[0] = esp.get_color(timeout=30)

display.clear()

"""
PICO is moving to crank

Wait for PICO to say when again
"""

display.message("MOVING TO CRANK", line=1)

while response is not "COLOR_4_READY":
    response = pico_msg()

color[3] = esp.get_color(timeout=30)

display.clear()

"""
PICO is moving to pressure plate

It'll then do the keypad, wait for keypad signal
"""

display.message("MOVING TO KEYPAD", line=1)

while response is not "KEYPAD_START":
response = pico_msg()

display.clear()
display.message("KEYPAD...", line=1)
Keypad.run()
color[1] = esp.get_color()

response = send_command("KEYPAD_DONE")

if response is "ACK: CONTINUING":
    display.message("DONE", line=2)
else:
    display.message("SMTH WENT WRONG", line=2)

display.clear()

"""
PICO is moving to check final antenna
"""

display.message("LAST COLOR", line=1)

while response is not "COLOR_2_READY":
    response = pico_msg()

color[1] = esp.get_color()

display.message("DONE", line=2)

display.clear()

