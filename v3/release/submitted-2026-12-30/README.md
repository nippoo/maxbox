# MaxBox Rev3 submission to JLCPCB

Both boards were submitted for quotation on 30 December 2026. The quote covers five PCBs of each design, with three assembled sets. Fabrication approval remains open.

| Board | Stackup | Standard assembly | BOM lines | Placements |
| --- | --- | --- | ---: | ---: |
| [Main](main_board/) | JLC04161H-7628, 1.6 mm | Top | 59 | 134 |
| [UI](ui_board/) | JLC04101H-7628, 1.0 mm | Both sides | 26 | 66 |

Each directory contains the Gerber and drill ZIP, BOM and placement CSVs used for the quote. The accompanying `order-settings.yaml` records the draft settings generated with `hw fab order v3` and the outstanding review items. Run `shasum -a 256 -c checksums.sha256` in this directory to verify the files.

## Before fabrication

- Confirm via filling with JLCPCB. The quote uses plugged vias and disables tenting. The board designs specify tenting. Confirm a flat, solderable surface on main AE3, U5 and U10 and UI U3, U4 and U9. The 24 AE3 anchor holes require nonconductive fill. Both 0.20 mm drill groups are classified as component holes. Keep the main J1 and AE4 lead holes open.
- Check registration at main U12 pin 6 and U10 pin 116. Review D17 polarity and Q5 orientation on the placement proof. Follow the [assembly notes](../../docs/ScillyBox-Rev3-assembly.md) for prototype qualification.
- Verify supplier capabilities and controlled impedance requirements for both boards. The quote includes no impedance test. Record final settings separately if they change and preserve this submission as quoted.
