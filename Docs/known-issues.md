# Known Issues and Ideas for v2.0

Open points of prototype v5 and ideas for the next version. Points 2–4 come from the
[user test](../README.md#user-test), points 7, 8, 10 and 11 from testing the assembled prototype.

| No. | Issue | Impact | Idea for v2.0 |
|---|---|---|---|
| 1 | The switch sits in the battery line | The battery only charges while the device is switched on | Wire the switch differently or use the enable pin of the XIAO |
| 2 | Fitting the push button is fiddly: there is little room inside the handle housing for the rubber ring and the nut | First-time users need extra explanation for this step (see assembly guide, step 2) | More room around the switch, e.g. a larger front opening or a switch mounted in a separate insert |
| 3 | Users intuitively hold the device by the light tube instead of the handle housing | The intended ergonomics (grip in the waisted handle, battery weight in the hand) are not self-explanatory | Make the grip zone more obvious: pronounced thumb rest or grip texture on the handle, smooth and clearly separated light tube |
| 4 | The push button gets in the way when holding the handle housing | The switch can be pressed by accident | Recess the switch or move it to the rear end of the handle |
| 5 | Heat build-up of the XIAO in the closed housing | Possible softening, camera drift | Ventilation slots, temperature test |
| 6 | No skin-contact cap or disposable cover | Hygiene between patients | Clip-on transparent contact disc as optional accessory |
| 7 | The camera flex cable (24-pin FPC between camera module and XIAO Sense board) is very sensitive | It can crack or come loose if it is bent sharply or pulled while the camera is placed in its pocket; the camera then stops working | Handle the cable with care during assembly (no sharp bends, do not pull on it). For v2.0: place the XIAO slightly higher so the cable is bent less |
| 8 | Illumination with a single LED is not uniform | In the last test the image was not evenly lit | Several LEDs arranged in a ring around the camera, or a diffuser in front of the LED |
| 9 | ~~No cover for the light tube and camera lens~~ **Solved (2026-12-15):** dust cap `01_Dust_Cap` | During transport and when the device is not in use, dust and scratches could reach the camera lens | The dust cap replaces the light tube via the same bayonet and closes the optics; the light tube itself is stored separately (a cap for the skin end of the tube is still open) |
| 10 | The Wi-Fi antenna lies loose in the handle housing and is not fixed | It can move, rattle and press on wires or the board | Clip or pocket for the antenna inside the housing |
| 11 | The wires are longer than needed, so the handle housing is crowded | Closing the housing is harder and wires can get pinched | Specify wire lengths in the wiring guide and add simple cable guides |
