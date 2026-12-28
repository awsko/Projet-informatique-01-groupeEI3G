import time
from grove.adc import ADC
from grove.grove_button import GroveButton

# Initialisation des capteurs
adc = ADC()
potentiometer = 0
button = GroveButton(22)

button_pressed = False


# Fonction appelée lors d'un appui
def on_press(t):
    global button_pressed
    button_pressed = True


# Fonction appelée lors du relâchement
def on_release(t):
    global button_pressed
    button_pressed = False


button.on_press = on_press
button.on_release = on_release


# Déterminer la direction
def read_direction():
    sensor_value = adc.read(potentiometer)

    if sensor_value < 460:
        return "left"
    elif sensor_value > 562:
        return "right"
    else:
        return "stop"


# Lire l'état du bouton
def read_jump():
    return button_pressed


# Programme de test
if __name__ == "__main__":
    try:
        while True:
            direction = read_direction()
            jump = read_jump()

            print(f"Direction : {direction} | Saut : {jump}")

            time.sleep(0.05)

    except KeyboardInterrupt:
        print("Programme arrêté")
