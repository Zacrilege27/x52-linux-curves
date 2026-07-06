# Hardware Notes

## Tested Device

Logitech / Saitek X52 Professional H.O.T.A.S.

Detected on Linux as:

```text
Logitech X52 Professional H.O.T.A.S.

# Stable input path used by the mapper:

/dev/input/by-id/usb-Logitech_X52_Professional_H.O.T.A.S.-event-joystick

| Linux Event    | Physical Control     | Notes                                  |
| -------------- | -------------------- | -------------------------------------- |
| `ABS_X`        | Stick X / Roll       | Curved                                 |
| `ABS_Y`        | Stick Y / Pitch      | Curved                                 |
| `ABS_RZ`       | Stick twist          | Linear passthrough                     |
| `ABS_Z`        | Main throttle        | Calibrated minimum; linear passthrough |
| `ABS_RX`       | Throttle rotary dial | Linear with deadzone                   |
| `ABS_RY`       | Throttle rotary dial | Linear with deadzone                   |
| `ABS_THROTTLE` | Slider               | Linear passthrough                     |
| `ABS_HAT0X`    | Hat horizontal       | Discrete `-1, 0, 1`                    |
| `ABS_HAT0Y`    | Hat vertical         | Discrete `-1, 0, 1`                    |

Button Mapping

The mapper forwards X52 button events through to the virtual device. Linux button labels are generic and do not always match the physical label on the HOTAS.

The BTN_BASE* codes correspond well to the three two-way toggle switches on the base of the stick.

Notes

The physical X52 may be grabbed exclusively by the script. When grabbed, games should receive input from the virtual joystick instead of the raw physical device.