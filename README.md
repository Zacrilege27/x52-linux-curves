# x52-linux-curves

A lightweight Python evdev/uinput mapper for using a Logitech/Saitek X52 Pro HOTAS on Linux with custom axis curves and deadzones.

Originally built for Elite Dangerous FA-off flying, especially as a Linux replacement for a Joystick Gremlin/vJoy style workflow.

## What it does

- Reads the physical X52 via evdev
- Applies configurable deadzones and response curves
- Emits a virtual joystick via uinput
- Can exclusively grab the physical X52 so games only receive the virtual device
- Passes through buttons and hats

## Status

Early but usable. Tested in Elite Dangerous on Linux/Proton.

## Requirements

- Linux
- Python 3
- python-evdev
- uinput support

## Usage

```bash
sudo python x52_mapper.py
