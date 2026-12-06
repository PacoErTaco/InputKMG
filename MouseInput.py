from pynput import mouse, keyboard

# MÉTODOS Y LISTENER DEL MOUSE
def position(x, y):
    print("\n[POSITION] Posición actual: {0}".format((x, y)))


def clicks(x, y, button, pressed):
    buttons = {
        mouse.Button.left: "izquierdo",
        mouse.Button.right: "derecho",
        mouse.Button.middle: "central (rueda)"
    }

    pressed_button = buttons.get(button, str(button))

    print("\n[CLICK] Click {0} en {1}".format(pressed_button, (x, y)))


def scroll(x, y, dx, dy):
    print(
        "\n[SCROLL] Scroll hacia {0} en {1}".format(
            "arriba" if dy > 0 else "abajo", (x, y)
        )
    )

mouse_listener = mouse.Listener(
    on_move=position,
    on_click=clicks,
    on_scroll=scroll
)


# MÉTODO Y LISTENER DE LA TECLA ESC
def press_esc(key):
    if key == keyboard.Key.esc:
        mouse_listener.stop()
        return False

esc_key = keyboard.Listener(
    on_press=press_esc,
)

# PROCESOS DE LOS LISTENERS

mouse_listener.start()
esc_key.start()

mouse_listener.join()
esc_key.join()