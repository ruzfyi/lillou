from gpiozero import Servo
import time

release_servo = Servo(12, min_pulse_width=0.0005, max_pulse_width=0.0024)
#con_servo = Servo(18, min_pulse_width=0.0005, max_pulse_width=0.0024)

def release(time_spacing=2):
    release_servo.min()
    time.sleep(time_spacing)
    release_servo.mid()
    time.sleep(time_spacing)
    release_servo.max()
    time.sleep(time_spacing)

def release_detach(): # disables the release
    release_servo.detach()


#def crank():
#    con_servo.max()
#    time.sleep(10)

#def crank_detach():
#    con_servo.detach()

