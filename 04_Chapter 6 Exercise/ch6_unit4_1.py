from gpiozero import LED
import serial

leds = [LED(14), LED(15)]

ser = serial.Serial('/dev/rfcomm0', 115200)
ser.close()
ser.open()

str = b'Bluetooth LED Control\r\n'
n = ser.write(str)

try:
    while True:
        if ser.readable():
            idx, cmd = ser.readline().split()
            if cmd == 'ON':
                leds[(idx-1) % 2].on()
                leds[(idx) % 2].off()
            else:
                leds[(idx-1) % 2].off()
                leds[(idx) % 2].on()
            print(idx, cmd)
except KeyboardInterrupt:
    pass
finally:
    ser.close()

