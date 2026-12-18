from utime import sleep
from led import LED

led = LED(25)

while 1:
    led.on()
    sleep(1)
    led.off()
    for i in range(0, 100, 2):
        led.value(i)
        sleep(0.1)