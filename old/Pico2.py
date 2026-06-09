import serial
import subprocess

# Ensure this matches your Pico's port
PORT = '/dev/ttyACM0' 
BAUDRATE = 115200

try:
    ser = serial.Serial(PORT, BAUDRATE, timeout=1)
    ser.reset_input_buffer()
    print("Listening for Pico...")

    while True:
        if ser.in_waiting > 0:
            # Read and clean up the incoming message
            line = ser.readline().decode('utf-8').strip()
            
            if line == "RUN_SCRIPT":
                print("\nTrigger received! Running the secondary script...")
                
                # Run your other python file and wait for it to finish.
                # Replace 'my_task.py' with the actual name of your file.
                subprocess.run(["python3", "LCD_PI/LCD_pi.py"])
                
                print("Task finished. Sending 'DONE' signal to Pico.")
                # Send the signal back to the Pico (must be in bytes)
                ser.write(b"DONE\n")
                
            elif line:
                # Print any other normal prints coming from the Pico
                print(f"Pico says: {line}")
                
except KeyboardInterrupt:
    print("\nClosing connection.")
    ser.close()