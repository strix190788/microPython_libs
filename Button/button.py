from machine import Pin
import time

class Button:
    def __init__(self, pin, mode=Pin.PULL_UP):
        self.btn_pin = Pin(pin, Pin.IN, mode)
        self.mode = mode
        self.debounce_time = 0
        self.count = 0
        self.count_mode = 'COUNT_FALLING'
        
        # Set initial state based on pull mode
        if self.mode == Pin.PULL_DOWN:
            self.unpressed_state = 0
            self.pressed_state = 1
        else:
            self.unpressed_state = 1
            self.pressed_state = 0
        
        self.previous_steady_state = self.btn_pin.value()
        self.last_steady_state = self.previous_steady_state
        self.last_flickerable_state = self.previous_steady_state
        self.last_debounce_time = 0

    def set_debounce_time(self, time_ms):
        self.debounce_time = time_ms

    def get_state(self):
        return self.last_steady_state

    def get_state_raw(self):
        return self.btn_pin.value()
    
    def read(self):
        return self.btn_pin.value()

    def is_pressed(self):
        if self.previous_steady_state == self.unpressed_state and self.last_steady_state == self.pressed_state:
            return True
        else:
            return False

    def is_released(self):
        if self.previous_steady_state == self.pressed_state and self.last_steady_state == self.unpressed_state:
            return True
        else:
            return False

    def set_count_mode(self, mode):
        if mode in ['COUNT_BOTH', 'COUNT_FALLING', 'COUNT_RISING']:
            self.count_mode = mode

    def get_count(self):
        return self.count

    def reset_count(self):
        self.count = 0

    def loop(self):
        current_state = self.btn_pin.value()
        current_time = time.ticks_ms()

        if current_state != self.last_flickerable_state:
            self.last_debounce_time = current_time
            self.last_flickerable_state = current_state

        if time.ticks_diff(current_time, self.last_debounce_time) >= self.debounce_time:
            self.previous_steady_state = self.last_steady_state
            self.last_steady_state = current_state

        if self.previous_steady_state != self.last_steady_state:
            if self.count_mode == 'COUNT_BOTH':
                self.count += 1
            elif (self.count_mode == 'COUNT_FALLING' and
                  self.previous_steady_state == 1 and
                  self.last_steady_state == 0):
                self.count += 1
            elif (self.count_mode == 'COUNT_RISING' and
                  self.previous_steady_state == 0 and
                  self.last_steady_state == 1):
                self.count += 1

    def wait_press(self):
        while 1:
            self.loop()
            if self.is_pressed():
                break
            
    def wait_release(self):
        while 1:
            self.loop()
            if self.is_released():
                break