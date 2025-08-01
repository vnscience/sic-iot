from gpiozero import MCP3008, DistanceSensor
from gpiozero import LED
from gpiozero import Button
from datetime import datetime

button = Button(23)
led = LED(14)
pot = MCP3008(7)
ultrasonic = DistanceSensor(echo = 21, trigger = 20)
file = open("/home/pi/Unit_Practice/distance_log.txt", "w")

while True:
    if button.when_pressed:
        dist = ultrasonic.distance * 100
        span = pot.value * 100 # for scaling
        dist, span = round(dist, 3), round(span,3)
        if dist <= span:
            led.on()
            print(f"scaled span : {span}, dist : {dist}")
            timestamp = datetime.now().strftime('%Y/%m/%d %HH %MM %SS')
            data = f"{timestamp} --> " \
                   f"distance : {dist} , span : {span}\n"
            file.write(data)
        else:
            led.off()
            print(f"Distance > span!! scaled span : {span}, dist : {dist}")
file.close()

