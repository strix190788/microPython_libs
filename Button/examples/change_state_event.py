from button import Button
import time

button = Button(12) 
button.set_debounce_time(50) 
while True:
    button.loop()
    if button.is_pressed():
        print("Button Pressed")
    if button.is_released():
        print("Button Released")
    time.sleep(0.1)  