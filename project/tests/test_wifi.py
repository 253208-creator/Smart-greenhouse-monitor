import time
from pack.wifi import WiFiThingSpeak


def main():
    cloud = WiFiThingSpeak()

    print("Connecting to Wi-Fi...")
    connected = cloud.ensure_connected()
    assert connected, "Wi-Fi connection failed! Check pack/config.py credentials."

    print("Sending test payload to ThingSpeak (T=24.5, H=55.0, P=1013.2)...")
    ok = cloud.send(field1=24.5, field2=55.0, field3=1013.2)
    print("Upload result:", "SUCCESS" if ok else "FAILED (check API key or 15s rate limit)")

    time.sleep(1)
    cloud.disconnect()


if __name__ == "__main__":
    main()
