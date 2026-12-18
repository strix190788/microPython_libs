from machine import Pin, PWM
from utime import sleep
class LED():
    
    def __init__(self, pin):
        self.led = PWM(Pin(pin))
        self.pin = pin
        self.led.freq(1000)
        self.state = False 

    def pwm(self, v):
        if v > 100:
            v = 100
        elif v < 0:
            v = 0
        self.led.duty_u16(v * 655)
        if v > 0:
            self.state = True
        else:
            self.state = False

    def on(self):
        self.pwm(100)
        self.state = True

    def off(self):
        self.pwm(0)
        self.state = False
    
    def value(self, v):
        if v == 0:
            self.off()
        else:
            self.on()
            
    def high(self):
        self.on()

    def low(self):
        self.off()
    
    def blink(self, prd):
        self.on()
        sleep(prd)
        self.off()
    
    def toggle(self):
        if self.state:
            self.off()
        else:
            self.on()
