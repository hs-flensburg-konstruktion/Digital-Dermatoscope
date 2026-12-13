# Dermatoscope Camera – Seeed XIAO ESP32S3 Sense

A standalone Wi-Fi camera system based on the Seeed Studio XIAO ESP32S3 Sense with an OV3660 camera module.

The system creates its own Wi-Fi network. Once connected, the camera can be operated through a web browser. No additional app or internet connection is required.

## 1. Features

* Live camera preview in a web browser
* Photo capture
* Video recording in MJPEG-AVI format
* Storage of photos and videos on a microSD card
* Preview and download of saved files
* Multiple file selection and combined file downloads
* Deletion of individual or multiple files
* Digital zoom for the live preview
* Automatic saving of the last selected zoom factor in the browser
* Visual and audio feedback when taking a photo
* Automatic creation of a dedicated Wi-Fi access point

## 2. Download the Project Files

1. Open the GitHub repository.
2. Open the [Firmware](../Firmware) folder.
3. Select Download ZIP (recommended V4).
4. Extract the downloaded ZIP file to your computer.

The project folder should contain the following two files:

* Firmware_V4.ino
* index_html.h

Important: Both files must be located in the same folder. The index_html.h file contains the web interface and is included directly in the Arduino program.

Next, open the file:

Firmware_V4.ino

## 3. Install the Arduino IDE

If you have not installed it yet, download and install the Arduino IDE.

Download:

https://www.arduino.cc/en/software

After installation, ESP32 support must be added.

Add ESP32 Support

1. Open Tools → Board → Boards Manager.
2. Search for esp32.
3. Install esp32 by Espressif Systems.

For this project, ESP32 Core version 3.0.7 is recommended as a starting point. Compatibility and the behavior of individual functions may differ with other versions.

## 4. Select the Correct Board

Connect the XIAO ESP32S3 Sense to your computer using a USB-C data cable.

In the Arduino IDE, select:

Tools → Board → esp32 → XIAO_ESP32S3

Next, check the board settings.

Recommended Settings

| Setting | Value |
|---|---|
| Board | XIAO_ESP32S3 |
| USB CDC On Boot | Enabled |
| CPU Frequency | 240 MHz |
| Flash Size | 8 MB |
| PSRAM | OPI PSRAM |
| Upload Speed | 921600 or 460800 if problems occur |
| Port | COM port of the XIAO (Windows) or corresponding USB port |

Especially important: PSRAM

Under:

Tools → PSRAM → OPI PSRAM

make sure that OPI PSRAM is selected.

Without correctly detected PSRAM, the camera cannot be initialized reliably. The UXGA camera configuration used in this project requires sufficient memory for image data.

The available menu options may vary slightly depending on the Arduino IDE and ESP32 Core versions.

## 5. Open the Project in the Arduino IDE

Open the file:

Firmware_V4.ino

Make sure that index_html.h is located in the same project folder.

## 6. Prepare the microSD Card

Insert a suitable microSD card into the card slot.

Recommended preparation:

1. Back up any existing data if necessary.
2. Format the card using FAT32.
3. Insert the card into the SD card slot.
4. Connect the board to your computer.

## 7. Upload the Program to the ESP32

Once the board and settings have been selected:

1. Connect the XIAO ESP32S3 Sense to your computer via USB.
2. Select the correct USB port under Tools → Port.
3. First, click Verify (checkmark icon).
4. Wait until compilation is complete.
5. Then click Upload (arrow icon).
6. Wait until the Arduino IDE reports that the upload was successful.


## 8. First Startup and Check

After a successful upload, the program starts automatically.

Open the Arduino IDE’s:

Tools → Serial Monitor

Set the baud rate to:

115200

Startup messages should now appear.

The following components are checked during startup:

* PSRAM
* Camera
* microSD card
* Wi-Fi access point
* Web server

If everything starts successfully, a message similar to the following will appear:

CAMERA READY!
http://192.168.4.1

If the camera cannot be initialized, an error message will appear. In this case, check the PSRAM setting and board configuration in particular.

## 9. Connect to the Dermatoscope Wi-Fi Network

After startup, the ESP32 creates its own Wi-Fi network.

The login details are:

| Setting | Value |
|---|---|
| Wi-Fi name (SSID) | Dermatoscope |
| Password | Password1234 |
| IP address | 192.168.4.1 |
| Web address | http://192.168.4.1 |

To connect:

1. Open the Wi-Fi settings on your computer, tablet, or smartphone.
2. Search for the network Dermatoscope.
3. Connect using the password Password1234.
4. Open a web browser.
5. Enter the following address:

http://192.168.4.1

The camera web interface should now appear.

Note: The Wi-Fi network is created directly by the ESP32. An internet connection is not required to operate the camera. While connected to this Wi-Fi network, your device may not be able to access the internet through another Wi-Fi network at the same time.

## 10. Camera and Storage Settings

The camera is initialized with the following settings:

| Setting | Value |
|---|---|
| Camera sensor | OV3660 |
| Image format | JPEG |
| Image resolution | UXGA (1600 × 1200 pixels) |
| JPEG quality | 8 |
| Frame buffer | 1 |
| Frame buffer memory | PSRAM |
| Video format | MJPEG in AVI |
| Video target frame rate | 8 FPS |

JPEG quality is controlled through the jpeg_quality parameter. With this setting, a lower numerical value generally means higher JPEG quality and a larger file size.

Actual image quality also depends on lighting, focus, the camera sensor, and recording conditions.


## 11. Changing the Wi-Fi Credentials

The Wi-Fi credentials can be changed in the source code.

At the beginning of the Firmware_V4.ino file, look for:

const char* ssid = "Dermatoscope";
const char* password = "Password1234";

Enter your preferred Wi-Fi name and password.

The sketch must then be compiled again and uploaded to the ESP32.

## 12. Notes and Limitations

* The system operates as a standalone Wi-Fi access point.
* An internet connection is not required.
* Photos and videos are stored on the microSD card.
* The zoom function only affects the live preview.
* The zoom factor is saved locally in the browser and not on the SD card.
* The power supply should not be interrupted during video recording.
* PSRAM must be available for the camera configuration used in this project.
* Actual operating time and stability depend on factors such as the power supply, SD card, and Wi-Fi environment.
