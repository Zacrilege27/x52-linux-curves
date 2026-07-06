```markdown
# Elite Dangerous Setup

This project was built and tested for Elite Dangerous on Linux/Proton.

## Recommended Workflow

1. Start the mapper before launching Elite Dangerous.


sudo python x52_mapper.py

2. Launch Elite Dangerous.
3. Open Controls.
4. Bind flight axes to the virtual device:

X52 Curved Virtual Joystick

5. Do not bind flight axes to the physical X52 if the mapper is grabbing the device.

What Elite Sees

Elite may still detect that the physical X52 exists, but when the mapper grabs the device, the raw physical device should not send input to the game.

This is expected.

The virtual joystick appears with generic button labels such as:

Joy 1
Joy 12
Joy 16

This is similar to how vJoy / Joystick Gremlin devices appear on Windows.

Tested Flight Scenario

Initial functional test included:

Launch from a Coriolis station
FA-off station exit
Hyperspace jump
Carrier approach
Boost maneuvering around carrier
Landing

Result: controls were usable and stable with no obvious vector drift.