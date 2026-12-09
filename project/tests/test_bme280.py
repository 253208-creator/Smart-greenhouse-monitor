from machine import I2C, Pin
import time
from pack.bme280 import BME280


def main():
    i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=400_000)

    devices = i2c.scan()
    print("I2C devices found:", [hex(d) for d in devices])
    assert 0x76 in devices, "BME280 (0x76) not found! Check SDA=GP4, SCL=GP5."

    sensor = BME280(i2c, addr=0x76)
    print("Reading BME280 values (Ctrl+C to stop)...")

    while True:
        temp = sensor.temperature()
        hum = sensor.humidity()
        press = sensor.pressure()
        print(f"T = {temp:.2f} °C | H = {hum:.2f} % | P = {press:.2f} hPa")
        time.sleep(1)


if __name__ == "__main__":
    main()
