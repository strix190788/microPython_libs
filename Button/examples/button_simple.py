from button import Button
import time

button = Button(12) 
while True:
    print(button.read())
    time.sleep(0.1)