from machine import Pin

class SevenSeg:
    def __init__(
        self,
        pin_a: const[uint8],
        pin_b: const[uint8],
        pin_c: const[uint8],
        pin_d: const[uint8],
        pin_e: const[uint8],
        pin_f: const[uint8],
        pin_g: const[uint8],
        pin_dp: const[uint8] = 30,
        has_dp: bool = False
    ):
        self.leds = [
            Pin(pin_a,Pin.OUT), #A
            Pin(pin_b,Pin.OUT), #B
            Pin(pin_c,Pin.OUT), #C
            Pin(pin_d,Pin.OUT), #D
            Pin(pin_e,Pin.OUT), #E
            Pin(pin_f,Pin.OUT), #F
            Pin(pin_g,Pin.OUT), #G
        ]
        self.nums = [
            [1,1,1,1,1,1,0], #0
            [0,1,1,0,0,0,0], #1
            [1,1,0,1,1,0,1], #2
            [1,1,1,1,0,0,1], #3
            [0,1,1,0,0,1,1], #4
            [1,0,1,1,0,1,1], #5
            [1,0,1,1,1,1,1], #6
            [1,1,1,0,0,0,0], #7
            [1,1,1,1,1,1,1], #8
            [1,1,1,1,0,1,1], #9
        ]
        self.has_dp = has_dp
        if has_dp:
            self.dp = Pin(pin_dp, Pin.OUT)
        self.clear()

    def clear(self):
        for i in range(7):
            self.leds[i].off()
        if self.has_dp:
            self.dp.off()

    def show(self,num: uint8):
        for i in range(7):
            self.leds[i].value(self.nums[num][i])