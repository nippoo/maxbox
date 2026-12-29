# ScillyBox Rev 3 assembly and bring-up

## Vehicle loom and service fixture

J1 is a Molex 43045-1200 header. Its mating cable housing is 43025-1200. Use the moulded circuit-1 mark or rib as the datum. The table numbers columns from that end. When inspecting the cable mating face, rotate the housing until the marked end is on the left and the six cavities in each row run horizontally. Identify the two rows by the mark. Looking into the wire-entry side reverses the view. [Molex housing](https://www.molex.com/en-us/products/part-detail/430251200) · [Molex circuit identification](https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/salesdrawingpdf/430/43025/430251208_sd.pdf)

| Cable mating face | Marked end | 2nd column | 3rd column | 4th column | 5th column | Far end |
|---|---|---|---|---|---|---|
| Row with circuit 1 | 1 CAN L | 2 CAN H | 3 GND | 4 iButton LED 1 | 5 1-Wire | 6 GND |
| Other row | 7 EV CAN H | 8 EV CAN L | 9 GND | 10 iButton LED 2 | 11 relay low-side output | 12 fused supply, 16 V maximum |

Both CAN ports are unterminated taps. Confirm the second CAN pair against the specific vehicle. Size the vehicle-side fuse for the installed wire and load. Confirm relay release and the state of both LED leads with the installed loom.

J3 is a six-contact Tag-Connect service footprint. Pins 1–6 are EN, DEBUG-VCC, ESP TX, GND, ESP RX and GPIO0. For bench power apply a current-limited nominal 12 V at pin 2 and use 3.3 V UART levels. Pin 2 feeds the protected buck inputs through a series diode. Connect adapter RX to pin 3 and adapter TX to pin 5. TP1 measures the protected input. TP12 is ESP USB D−, TP13 is ESP USB D+ and TP14 is modem NETLIGHT. Supply the board separately for USB test and provide a common ground.

## PCB assembly

- For the combined BOM, match the KiCad LCSC and MPN fields against the [supplier catalogue](supplier-catalog.csv). Use MPN alone for consigned U13. Exclude DNP parts, test points, the Tag-Connect landing and the PCB antenna.
- Set the distance between the facing PCB surfaces within 13.90–15.40 mm over the standoff tolerance range. The four mounting holes share an 86 mm square. Use dielectric hardware at the northwest mounting hole beside the LTE antenna. All fitted main-board components, including the 3.1 mm C63 capacitor, are on the top face. The underside carries bare service contacts and the soldered through-hole leads. Allow access to the nano-SIM, vehicle plug latch and bottom service pads. [Harwin mating heights, Appendix 1](https://www.tti.com/content/dam/tti-commons/supplier/harwin/doc/harwin-kontrol-component-specification.pdf) · [Taoglas LTE integration](https://www.taoglas.com/datasheets/PA.26A.pdf)
- Fit the GNSS patch on the component side and solder its feed from the underside. AE4 uses a 1.20 mm finished plated hole, a 1.60 mm top land and a 2.20 mm bottom land. The 3.0 mm top/inner and 3.5 mm bottom copper relief surround the feed. The larger finished hole and top land accommodate the 1.05 mm maximum pin and multilayer annular-ring tolerance. Confirm insertion and solder wetting on the first board. [Taoglas mechanical drawing and integration guide, §§3 and 4](https://www.taoglas.com/datasheets/CGGBP.25.4.A.02.pdf)
- Leave main C44, C67 and C75–C77 open. Leave UI C134–C136 open for initial NFC tuning. UI U13 is the NXP PCA9412AUKZ in WLCSP-9, designated for consignment. Check the current JLCPCB assembly category and availability against the combined BOM when quoting. [NXP boost converter](https://www.nxp.com/docs/en/data-sheet/PCA9412.pdf)

## First article

| Check | Measurement or setup |
|---|---|
| Input and modem | Exercise startup at the intended minimum and at 16 V with the production loom. Scope both buck inputs during hot plug, then scope U10 VBAT at pads 55–57 during maximum transmit bursts. Keep VBAT at or above 3.4 V. Check input-diode and inductor temperature at maximum continuous load. Validate the raw battery ADC against a meter. The nominal 470 kΩ / 100 kΩ divider produces 2.81 V at 16 V. |
| NFC and LED current | Fit the UI and enclosure, measure coil L/Q and the differential match at 13.56 MHz, then tune against the intended phone and windscreen. Check damping-resistor temperature at full field and repeat transactions at 50 and 100 mm. The fitted 10 kΩ IREF resistors set about 7.35 mA per colour output and about 353 mA for 48 outputs at full duty. Verify visibility and lux readings through the diffuser. |
| GNSS and radios | Confirm U12 supply at 1.8 V, PON assertion during GNSS operation and shutdown when the modem removes the rail. Check C/N₀ with LTE idle and transmitting. Verify installed LTE and EU868 return loss and Wi-Fi performance with the housing, cable and mounting hardware fitted. |
| ESP and vehicle I/O | Build for ESP32-S3-WROOM-1-N16R2. TWAI TX/RX are GPIO8/18. Vehicle voltage is ADC1 channel 9 on GPIO10. The RAK UART uses ESP TX13/RX14, and the modem uses TX4/RX6. Test 1-Wire low level and rise time with the real cable, and verify iButton LED polarity/current. The three inline MAX9940 protectors introduce series resistance. |
| UI and CAN firmware | UI I²C uses GPIO11/12 and 7-bit addresses 0x28 and 0x2B for the LP5024 drivers, 0x29 for the LTR-303 and 0x2A for the PN7161. Keep VEN on GPIO1 asserted during autonomous polling and wake on GPIO21. Use SPI for the MCP2518FD, with CS/INT/SCK/MOSI/MISO on GPIO38/39/40/41/42. Start at 8 MHz SCK with the fitted 20 MHz crystal. |
