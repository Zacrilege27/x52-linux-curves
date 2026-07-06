#!/usr/bin/env python3

from evdev import InputDevice, UInput, AbsInfo, ecodes as e

X52_PATH = "/dev/input/by-id/usb-Logitech_X52_Professional_H.O.T.A.S.-event-joystick"

VIRT_MIN = -32768
VIRT_MAX = 32767

GRAB_X52 = True  # leave False for now while testing/binding

AXES = {
    e.ABS_X: {
        "name": "Roll",
        "min": 0,
        "max": 1023,
        "deadzone": 0.02,
        "curve": [
            (-1.000, -1.000), (-0.788, -0.856), (-0.640, -0.644),
            (-0.512, -0.352), (-0.276, -0.084), (-0.156, -0.036),
            (0.000, 0.000),
            (0.156, 0.036), (0.276, 0.084), (0.512, 0.352),
            (0.640, 0.644), (0.788, 0.856), (1.000, 1.000),
        ],
    },
    e.ABS_Y: {
        "name": "Pitch",
        "min": 0,
        "max": 1023,
        "deadzone": 0.02,
        "curve": [
            (-1.000, -1.000), (-0.876, -0.952), (-0.772, -0.816),
            (-0.572, -0.504), (-0.264, -0.124), (-0.136, -0.028),
            (0.000, 0.000),
            (0.136, 0.028), (0.264, 0.124), (0.572, 0.504),
            (0.772, 0.816), (0.876, 0.952), (1.000, 1.000),
        ],
    },
    e.ABS_RZ: {
        "name": "Twist",
        "min": 0,
        "max": 1023,
        "deadzone": 0.03,
        "curve": None,  # linear passthrough
    },
    e.ABS_Z: {
        "name": "Throttle",
        "min": 14,
        "max": 255,
        "deadzone": 0.05,
        "curve": None,
    },
    e.ABS_RX: {
        "name": "Dial X",
        "min": 0,
        "max": 255,
        "deadzone": 0.1,
        "curve": None,
    },
    e.ABS_RY: {
        "name": "Dial Y",
        "min": 0,
        "max": 255,
        "deadzone": 0.07,
        "curve": None,
    },
    e.ABS_THROTTLE: {
        "name": "Slider",
        "min": 0,
        "max": 255,
        "deadzone": 0.00,
        "curve": None,
    },
    e.ABS_HAT0X: {
        "name": "Hat X",
        "min": -1,
        "max": 1,
        "deadzone": 0.00,
        "curve": None,
    },
    e.ABS_HAT0Y: {
        "name": "Hat Y",
        "min": -1,
        "max": 1,
        "deadzone": 0.00,
        "curve": None,
    },
}

def normalize(value: int, phys_min: int, phys_max: int) -> float:
    return ((value - phys_min) / (phys_max - phys_min)) * 2.0 - 1.0

def apply_deadzone(x: float, dz: float) -> float:
    if abs(x) < dz:
        return 0.0
    sign = -1 if x < 0 else 1
    return sign * ((abs(x) - dz) / (1.0 - dz))

def apply_curve(x: float, points) -> float:
    if points is None:
        return x

    if x <= points[0][0]:
        return points[0][1]
    if x >= points[-1][0]:
        return points[-1][1]

    for i in range(len(points) - 1):
        x0, y0 = points[i]
        x1, y1 = points[i + 1]
        if x0 <= x <= x1:
            t = (x - x0) / (x1 - x0)
            return y0 + t * (y1 - y0)

    return x

def denormalize(x: float) -> int:
    x = max(-1.0, min(1.0, x))
    return int(x * VIRT_MAX)

def process_axis(value: int, cfg: dict) -> int:
    x = normalize(value, cfg["min"], cfg["max"])
    x = apply_deadzone(x, cfg["deadzone"])
    x = apply_curve(x, cfg["curve"])
    return denormalize(x)

def main():
    x52 = InputDevice(X52_PATH)

    if GRAB_X52:
        try:
            x52.grab()
            print("X52 grabbed exclusively.")
        except OSError as ex:
            print(f"Failed to grab X52: {ex}")
            return

    button_codes = [
        e.BTN_TRIGGER, e.BTN_THUMB, e.BTN_THUMB2, e.BTN_TOP, e.BTN_TOP2,
        e.BTN_PINKIE, e.BTN_BASE, e.BTN_BASE2, e.BTN_BASE3, e.BTN_BASE4,
        e.BTN_BASE5, e.BTN_BASE6, 300, 301, 302, e.BTN_DEAD,
        *range(e.BTN_TRIGGER_HAPPY1, e.BTN_TRIGGER_HAPPY24),
    ]

    capabilities = {
        e.EV_ABS: [
            (e.ABS_X, AbsInfo(0, VIRT_MIN, VIRT_MAX, 0, 0, 0)),
            (e.ABS_Y, AbsInfo(0, VIRT_MIN, VIRT_MAX, 0, 0, 0)),
            (e.ABS_RZ, AbsInfo(0, VIRT_MIN, VIRT_MAX, 0, 0, 0)),
            (e.ABS_Z, AbsInfo(0, VIRT_MIN, VIRT_MAX, 0, 0, 0)),
            (e.ABS_RX, AbsInfo(0, VIRT_MIN, VIRT_MAX, 0, 0, 0)),
            (e.ABS_RY, AbsInfo(0, VIRT_MIN, VIRT_MAX, 0, 0, 0)),
            (e.ABS_THROTTLE, AbsInfo(0, VIRT_MIN, VIRT_MAX, 0, 0, 0)),
            (e.ABS_HAT0Y, AbsInfo(0, VIRT_MIN, VIRT_MAX, 0, 0, 0)),
            (e.ABS_HAT0X, AbsInfo(0, VIRT_MIN, VIRT_MAX, 0, 0, 0)),
        ],
        e.EV_KEY: button_codes,
    }

    ui = UInput(capabilities, name="X52 Curved Virtual Joystick", version=0x3)

    print(f"Reading from: {x52.path} - {x52.name}")
    print(f"Writing to: {ui.device.path} - X52 Curved Virtual Joystick")

    for event in x52.read_loop():
        if event.type == e.EV_ABS and event.code in AXES:
            cfg = AXES[event.code]
            out = process_axis(event.value, cfg)
            ui.write(e.EV_ABS, event.code, out)
            ui.syn()
            print(f"{cfg['name']:5s} raw={event.value:4d} -> virtual={out:6d}")
        elif event.type == e.EV_KEY:
            ui.write(e.EV_KEY, event.code, event.value)
            ui.syn()
            print(f"Button code={event.code} value={event.value}")

if __name__ == "__main__":
    main()