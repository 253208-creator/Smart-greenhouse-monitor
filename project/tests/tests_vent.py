import time
from pack.vent import set_fan_rpm


def main():
    FAN_PIN = 19

    print("1) Fan OFF (0%)")
    set_fan_rpm(FAN_PIN, 0.0)
    time.sleep(2)

    print("2) Low speed from standstill (35% + 300 ms 100% kickstart)")
    set_fan_rpm(FAN_PIN, 0.35)
    time.sleep(4)

    print("3) Medium speed (65%)")
    set_fan_rpm(FAN_PIN, 0.65)
    time.sleep(3)

    print("4) Full speed (100%)")
    set_fan_rpm(FAN_PIN, 1.0)
    time.sleep(3)

    print("5) Fan STOP (0%)")
    set_fan_rpm(FAN_PIN, 0.0)
    print("Fan test finished.")


if __name__ == "__main__":
    main()
