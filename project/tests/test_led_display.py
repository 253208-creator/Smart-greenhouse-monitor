from machine import I2C, Pin
import time
from pack.led_display import OLED


def main():
    i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=400_000)
    devices = i2c.scan()
    print("I2C devices found:", [hex(d) for d in devices])

    addr = 0x3C if 0x3C in devices else (0x3D if 0x3D in devices else None)
    assert addr is not None, "OLED display not found on I2C0!"

    oled = OLED(128, 64, i2c, addr)

    # Border check (verifies column offset 0x02 without horizontal shift)
    oled.fill(0)
    oled.rect(0, 0, 128, 64, 1)
    oled.text("OLED SH1106 OK", 8, 12)
    oled.text(f"Addr: {hex(addr)}", 8, 28)
    oled.text("128x64 I2C0", 8, 44)
    oled.show()
    print("OLED test pattern rendered.")

    time.sleep(3)

    # Dynamic counter test
    for i in range(10):
        oled.fill(0)
        oled.text("Refresh test:", 8, 16)
        oled.text(f"Frame {i + 1} / 10", 8, 36)
        oled.show()
        time.sleep_ms(300)


if __name__ == "__main__":
    main()
