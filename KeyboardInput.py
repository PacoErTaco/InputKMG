from pynput import keyboard

def on_press(key):
    try:
        print('Tecla pulsada: {0}'.format(key))
    except AttributeError:
        print('Tecla especial pulsada: {0}'.format(key))

def on_release(key):
    print('Tecla sin pulsar: {0}'.format(key))
    if key == keyboard.Key.esc:
        return False

# def press_esc(key):
#     if key == keyboard.Key.esc:
#         mouse_listener.stop()
#         return False

keyboard_listener = keyboard.Listener(
    on_press=on_press,
    on_release= on_release
)

keyboard_listener.start()
keyboard_listener.join()