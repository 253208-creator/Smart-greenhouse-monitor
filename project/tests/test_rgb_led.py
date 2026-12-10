import time
from pack.rgb_led import RGBLed


def main():
    rgb = RGBLed(2, 3, 12)

    print("Testing individual channels (R -> G -> B)...")
    rgb.set_color(1, 0, 0)  # Red
    time.sleep(1)
    rgb.set_color(0, 1, 0)  # Green
    time.sleep(1)
    rgb.set_color(0, 0, 1)  # Blue
    time.sleep(1)

    print("Testing application states (Idle=Red, Ventilating=Green)...")
    for _ in range(3):
        print("State: IDLE (Red)")
        rgb.update_ventilation_status(False)
        time.sleep(1.5)

        print("State: VENTILATING (Green)")
        rgb.update_ventilation_status(True)
        time.sleep(1.5)

    rgb.off()
    print("RGB LED test finished.")


if __name__ == "__main__":
    main()
