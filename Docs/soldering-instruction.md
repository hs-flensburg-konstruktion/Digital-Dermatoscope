# Soldering Instruction

## Required tools and materials

- Soldering iron
- Solder wire
- Crimping pliers
- Xiao ESP32S3 Sense with camera module
- 1 common LED
- The rechargeable battery
- The button
- Recommended: about 15 cm of electrical wire, preferably red and black for easier identification

## Recommendations

Fix the wires from above the circuit board, as shown in the second picture, as best as possible because the sides of the ESP32S3 Sense must still fit inside the lid. Keep the wires short; otherwise, they act like springs when the electronics are installed in the main body and make assembly more difficult.

## Wiring overview

1. Solder a positive (red) wire to the anode (the long leg) of the LED.
2. Solder a negative (black) wire to the cathode (the short leg) of the LED.
3. Solder the red LED wire to the **3V3** pin on the ESP32S3 Sense.
4. Solder the black LED wire to the **GND** pin.
5. Join the red wires of the battery and the button together.
6. Connect the black wire of the button to the **+** terminal of the ESP32S3 Sense.
7. Connect the black wire of the battery to the **-** terminal.

## Assembly photos

### Component and wire overview

![Soldering setup with the ESP32S3 Sense, battery, LED, and wires](../Images/assembly/Soldering(1).jpeg)

### ESP32S3 Sense wiring detail

![Close-up of the soldered wires on the ESP32S3 Sense](../Images/assembly/Soldering(2).jpeg)
