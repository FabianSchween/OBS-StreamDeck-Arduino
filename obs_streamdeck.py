import serial
import pyautogui
import time

SERIAL_PORT = "COM3"   # Bei dir steht im Arduino Serial Monitor COM3
BAUD_RATE = 9600

HOTKEYS = {
    "SCENE_1": ("ctrl", "alt", "1"),
    "SCENE_2": ("ctrl", "alt", "2"),
    "MIC_MUTE": ("ctrl", "alt", "m"),
    "RECORD_TOGGLE": ("ctrl", "alt", "r"),
}

def main():
    print("Connecting to Arduino...")
    arduino = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
    time.sleep(2)

    print("DIY OBS Streamdeck running.")
    print("Press CTRL + C to stop.")

    while True:
        command = arduino.readline().decode("utf-8", errors="ignore").strip()

        if command:
            print(f"Command received: {command}")

        if command in HOTKEYS:
            pyautogui.hotkey(*HOTKEYS[command])
            print(f"Hotkey sent: {HOTKEYS[command]}")

if __name__ == "__main__":
    main()