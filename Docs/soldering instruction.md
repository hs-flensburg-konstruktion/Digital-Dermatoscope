# Soldering Instruction

## Required tools and materials: 
•	Soldering iron
•	Solder Wire
•	Crimping pliers 
•	Xiao ESP32S3 Sense with camera module
•	1x common LED
•	The rechargeable battery
•	The button
•	Recommended: About 15cm of electrical wires, preferably red and black for easier identification 
## Recommendations:
 It is recommended, that you try to fix the wires from above the circuit board(as seen in the second picture) to the best of your ability, 
 since the sides of the ESP still need to fit into the lid.
 Also, the wires shouldn`t be too long because otherwise they act like a spring when you stuff them inside the main body, making assembly a bit thougher.

## Wiring schematic
![Wiring schematic: battery, push button, JST-PH plug behind the button, XIAO, LED](../Images/wiring/wiring_diagram.png)

The full wiring with the connection table is in the [assembly guide, step 3](assembly.md#step-3--wiring).

> **Note:** the description below and the photos show the prototype wiring, with the battery soldered directly to the
> button and the ESP. The planned wiring is the one in the schematic and in the assembly guide: the battery's
> JST-PH plug is cut off and re-attached behind the button, and the mating socket is soldered to the BAT pads of
> the XIAO. The LED stays on 3V3 / GND as described below.

## Short description:
First, you solder a positive (red) wire to the anode (long leg) of the LED, and a black (negative) wire to the cathode (short leg).
Then you solder the red wire to the “3V3”-port on the ESP and the black wire to the “GRND”-port.
Then you solder the red wires of the battery and the button together.
The black wire of the button is then fixed to the “+”-port of the ESP, and the black wire of the battery to the “-“-port.

![Soldering(1).jpeg](../Images/assembly/Soldering(1).jpeg)


![Soldering(2).jpeg](../Images/assembly/Soldering(2).jpeg)
