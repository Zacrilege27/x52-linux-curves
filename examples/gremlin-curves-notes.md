```markdown
# Joystick Gremlin Curve Notes

The initial roll and pitch curves were adapted from an existing Joystick Gremlin profile.

The current implementation does not perform true cubic spline interpolation. Instead, it uses linear interpolation between Gremlin control points.

This was chosen because it is simple, readable, and already close enough for practical testing.

## Roll Curve

[
    (-1.000, -1.000), (-0.788, -0.856), (-0.640, -0.644),
    (-0.512, -0.352), (-0.276, -0.084), (-0.156, -0.036),
    (0.000, 0.000),
    (0.156, 0.036), (0.276, 0.084), (0.512, 0.352),
    (0.640, 0.644), (0.788, 0.856), (1.000, 1.000),
]

## Pitch Curve

[
    (-1.000, -1.000), (-0.876, -0.952), (-0.772, -0.816),
    (-0.572, -0.504), (-0.264, -0.124), (-0.136, -0.028),
    (0.000, 0.000),
    (0.136, 0.028), (0.264, 0.124), (0.572, 0.504),
    (0.772, 0.816), (0.876, 0.952), (1.000, 1.000),
]

Future Direction

Possible future improvements:

Parse Joystick Gremlin XML directly
Support true cubic spline interpolation
Move curve definitions into a config file
Support per-axis calibration and asymmetric deadzones