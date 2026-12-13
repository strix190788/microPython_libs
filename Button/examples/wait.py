from button import Button

button = Button(12)

button.wait_press()
print("Button pressed")
button.wait_release()
print("Button Released")