from machine import Pin, PWM
from utime import sleep
class LED():
    
    def __init__(self, pin):
        self.led = PWM(Pin(pin))
        self.pin = pin
        self.led.freq(1000)

    def value(self, v):
        if v > 100:
            v = 100
        elif v < 0:
            v = 0
        self.led.duty_u16(v * 655)

    def on(self):
        self.value(100)

    def off(self):
        self.value(0)

    def high(self):
        self.value(100)

    def low(self):
        self.value(0)
    
    def blink(self, prd):
        self.on()
        sleep(prd)
        self.off()