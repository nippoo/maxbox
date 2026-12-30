# MaxBox open-source hardware

MaxBox is a vehicle access controller. It reads contactless cards, locks and unlocks the doors over CAN, and reports vehicle telemetry. This repository contains the KiCad schematics and PCB layouts, 3D design files and [ESP-IDF firmware for v1](v1/firmware/).

## Hardware revisions

- [v1](v1/) (January 2023) combined an ESP32, an MFRC522 card reader with a PCB loop antenna, eight RGB LEDs and a single CAN interface on one circular board.
- [v2](v2/) (March 2023) moved to the ESP32-S3 and added a SIM7600E modem for LTE and GNSS, an 868 MHz LoRa radio and an ambient light sensor. This prototype never went into fleet service.
- [v3](v3/) was [submitted to JLCPCB for quotation](v3/release/submitted-2026-12-30/) on 30 December 2026. The [main board](v3/electronics/main_board/) adds a second CAN interface and a relay output, and uses an A7672E modem and a RAK3172 LoRa module. The [front panel board](v3/electronics/ui_board/) carries a PN7161 NFC reader, its antenna, 16 RGB LEDs and the ambient light sensor.
