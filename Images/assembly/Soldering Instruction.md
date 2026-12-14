# Soldering Instruction

## Required tools and materials

- Soldering iron
- Solder wire
- Crimping pliers
- XIAO ESP32S3 Sense with camera module
- 1 common LED
- Rechargeable battery
- Button
- Recommended: about 15 cm of electrical wire, preferably red and black for easier identification

## Recommendations

It is recommended that the wires be fixed above the circuit board, as shown in the second picture, to the best of your ability, since the sides of the XIAO still need to fit into the lid. The wires should not be too long; otherwise, they act like a spring when they are put inside the main body, making assembly more difficult.

![Overview of the components and wiring](soldering-overview.png)

## Short description

1. Solder a positive (red) wire to the anode (long leg) of the LED and a black (negative) wire to the cathode (short leg).
2. Solder the red wire to the **3V3** port on the XIAO and the black wire to the **GND** port.
3. Join the red wires of the battery and the button together.
4. Connect the black wire of the button to the **+** port on the XIAO and the black wire of the battery to the **-** port.

![XIAO and soldered connections](soldering-wiring-detail.png)
