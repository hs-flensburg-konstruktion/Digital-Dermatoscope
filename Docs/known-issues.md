# Known Issues and Ideas for v2.0

Open points of prototype v5 and ideas for the next version. Points 3–5 come from the
[user test](../README.md#user-test).

| No. | Issue | Impact | Idea for v2.0 |
|---|---|---|---|
| 1 | The USB-C port of the XIAO cannot be reached from outside | The device has to be opened for charging or flashing | Charging opening in the housing, or charge the battery externally |
| 2 | The switch sits in the battery line | The battery only charges while the device is switched on | Wire the switch differently or use the enable pin of the XIAO |
| 3 | Fitting the push button is fiddly: there is little room inside the handle housing for the rubber ring and the nut | First-time users need extra explanation for this step (see assembly guide, step 2) | More room around the switch, e.g. a larger front opening or a switch mounted in a separate insert |
| 4 | Users intuitively hold the device by the light tube instead of the handle housing | The intended ergonomics (grip in the waisted handle, battery weight in the hand) are not self-explanatory | Make the grip zone more obvious: pronounced thumb rest or grip texture on the handle, smooth and clearly separated light tube |
| 5 | The push button gets in the way when holding the handle housing | The switch can be pressed by accident | Recess the switch or move it to the rear end of the handle |
| 6 | Heat build-up of the XIAO in the closed housing | Possible softening, camera drift | Ventilation slots, temperature test |
| 7 | No skin-contact cap or disposable cover | Hygiene between patients | Clip-on transparent contact disc as optional accessory |

## Solved during development

| Problem | Solution in v5 |
|---|---|
| The LED was not held firmly by the crush ribs in its bore | Three snap fingers now hook over the LED collar |
| The locking bar was slightly too short to hold the XIAO reliably | Bar lengthened at the +Y end, groove in the side wall deepened accordingly |
