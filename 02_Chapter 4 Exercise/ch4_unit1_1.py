from gpiozero import LED
import psutil
from time import sleep
from datetime import datetime

led_yellow = LED(20)
led_red = LED(21)
file = open("/home/pi/Unit_Practice/disk_usage_log.txt", "w")

while True:
    disk_usage = psutil.disk_usage('/').percent
    if disk_usage > 60: # usage over 60%
        led_yellow.on()
        led_red.off()
    elif disk_usage > 30: # usage over 30%
        led_yellow.off()
        led_red.on()
    data = f"{datetime.now().strftime('%Y/%m/%d %HH %MM %SS')} " \
           f"disk usage(%) : {disk_usage}% \n"
    file.write(data)
    sleep(3)
file.close()




