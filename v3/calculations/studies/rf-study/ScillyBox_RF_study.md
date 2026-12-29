# ScillyBox rev3 RF and mechanical study

22 November 2026 • GoEV CarShare • dashboard installation on the Isles of Scilly

Build the first pair with the same base outline, UI stack and harness. Populate Radtenna BM-02007 on one and Taoglas PA.26A on the other. Use Antenova Velox SR4I052 for EU868, the existing Molex patch for GNSS and the ESP32-S3-WROOM-1 for both 2.4 GHz links. The strongest reason to keep two LTE builds is that the cheaper antenna has good B3 efficiency but weak gain in one measured plane. Dashboard orientation can determine which one actually wins. Make the NFC head adjustable in height and tilt during vehicle trials.

## What rev2 actually contains

The editable board and the 27 December 2023 17:52:55 production BOM agree. The separate v2/manufacture export describes a materially different build. Establish which board is in each test car from the marking or a photograph.

| Function | Editable rev2 and later production BOM | Other manufacturing BOM |
|---|---|---|
| LTE | U10 SIM7600E, C2995536, on E-H-named land pattern. AE3 MD1506-12N. AUX_ANT pad 59 explicitly NC | U6 SIM7600E, same RainSun antenna at AE2 |
| LoRa | U8 Vollgo SX1276S8S+T-X1, C718834, module with antenna output. AE2 AN1603-868 | U10 value SX1262SXS+T, C718838 maps to SX1262S8S+T-X1, AE4 AN1603-868 |
| GNSS | AE4 Molex 204286-0001, FL1 TA1175A (C337645), U12 BGA524N6 | AE1 GPS1003, SAFEA1G58KA0F00R15 and BGU7005 |
| UI and Wi-Fi | MFRC522, nominal 95 mm three-turn loop, 16 RGB LEDs near radius 53 mm, ESP32-S3-WROOM-1 | MFRC522, eight LEDs, integrated-antenna ESP32-S3-WROOM-1 |
| Mechanics | 1.6 mm four-layer board, rounded outline reaching X ±56 mm, opposite notches, three Ø3.6 mounting holes | A generic 100 mm description in the README is insufficient for case design |

The RainSun LTE feed point is at a footprint origin about 38 mm from board centre; the LoRa footprint is at radius 41 mm. Both share the same PCB as the large NFC winding and outer LEDs. These arrangements differ from the straight edge and counterpoise used in antenna characterisation. Their actual performance remains an open measurement. The available antenna calibration workbook is zero bytes.

Rev2 uses 0.29337 mm traces on portions of the main LTE, LoRa and patch feeds. Its project declares 0.48 mm from F.Cu to the first inner copper and relative permittivity 4.5. Coplanar ground spacing, layer continuity and launch geometry affect impedance. Specify 50 Ω grounded coplanar waveguide with the fabricator's pressed stack and a coupon. Keep a continuous reference and ground stitching along feeds up to the clearance boundary. Move matching and a de-embeddable test launch directly to each feed. An unselected U.FL branch should end at the selector without an RF stub. The manufacturer radiator, ground cut and tuning network belong together.

## LTE on Scilly

SIM7600E supports FDD B1/3/5/7/8/20 and TDD B38/40/41. B28 would require a modem change. Qualify both halves of B3 and B20 first, then B8, B1 and B7. Ofcom's maps indicate predicted service; they do not establish a band for a particular St Mary's parking bay. Survey with the intended SIM and operator at the actual pickup bays and routes. Log band, EARFCN, PCI, RSRP, RSRQ, SINR, attachment time and a repeatable uplink transaction. Log cell changes and vehicle heading. [SIMCom](https://www.simcom.com/product/SIM7600.html) · [Ofcom](https://www.ofcom.org.uk/mobile-coverage-checker)

### BM-02007 Mini-me

The supplied April 2025 report describes a Rev 1 antenna and development board. Figure 12 gives chamber efficiency; the following are estimates from the blue trace, digitised with linear axes and interpolated at 1 MHz. Rounded numbers reflect the graph resolution. Averages weight frequencies uniformly.

| Band | Uplink MHz | UL min / mean | Downlink MHz | DL min / mean |
|---|---|---|---|---|
| B3 | 1710–1785 | 56 / 64% | 1805–1880 | 59 / 62% |
| B20 | 832–862 | 47 / 49% | 791–821 | 45 / 51% |
| B8 | 880–915 | 57 / 60% | 925–960 | 53 / 54% |
| B1 | 1920–1980 | 56 / 59% | 2110–2170 | 39 / 41% |
| B7 | 2500–2570 | 26 / 29% | 2620–2690 | 42 / 50% |

At 1714.25 MHz one azimuth cut spans −12.62 to −4.78 dB and the elevation cut peaks at +1.45 dB. At 1800.25 MHz the respective peaks are −5.42 and +1.62 dB. Map the supplier's axes to the installed board before treating a cut as the horizon. A slow vehicle rotation or four headings at a fixed parking spot is worth more here than another nominal peak-gain figure.

Figure 15 uses a series 3.9 pF capacitor followed by an antenna-side shunt 8.2 nH. Preserve pads for a third element. The supplied R3 Gerbers have a 54.0 × 131.0 mm two-copper-layer board outline. From the short-edge corner, the three slotted contacts lie at 8.5, 34.5 and 50.0 mm along the edge, 3.0 mm inboard. The long slot is at 8.5 mm. This fixes the orientation of the interface; use the actual Gerbers for pad and slot shapes. Confirm the current antenna body drawing, height, pin roles, material stack, parts supply, and whether Rev 1 tuning carries over before releasing the enclosure or footprint. The orange STEP envelope reserves 54 × 8 × 16 mm; only the contact geometry has been established.

In a sensitivity simulation shifting the entire measured response up 30 MHz reduced B3 UL mean from 63.5% to 57.5% (minimum 49.3%). A −30 MHz shift raised the mean to 66.3%. DL mean varied from 61.7–64.0%. This perturbation preserves the measured curve shape; real metal, feed losses and a different ground also change efficiency and pattern.

### Alternatives and diversity

PA.26A occupies 35 × 5 × 6 mm. Taoglas reports 54.7% across 1710–2200 MHz, 72.8% across 824–960 and 37.2% across 698–806. The 54.7% group average cannot establish the B3 winner. Reference PCB 110 × 40 mm. Place on a short edge, implement the 5 mm all-layer setback from its mechanical pads, keep metal components 20 mm away where practicable and provide at least 3 mm enclosure clearance. The drawing shows a provisional floorplan reserve; route from the vendor artwork. The manufacturer's plastic-covered measurements make it a useful enclosed-product comparator. [Taoglas](https://www.taoglas.com/datasheets/PA.26A.pdf)

RainSun MD1506-12N explicitly includes 1710–1880 MHz. Its approximately 100 × 44 mm reference ground and 11 mm empty region are material. It is viable as a B3 control; its DCS/GSM design and published range do not demonstrate full B20/B1/B7 coverage. Compare rev2 plus an external antenna on its selected test port before changing the module. [RainSun detailed sheet](https://static.maritex.eu/file/display/g4XWJDrK73tM2tye5cvyP998K8bnX7L9/GSM-ANT-MD1506.pdf)

Route AUX to an independently selectable, matched connector. Use an orthogonally oriented adhesive LTE flex along the south enclosure wall during development. Measure main-to-AUX S21 and OTA receive performance. The antenna patterns and common vehicle ground matter alongside scalar isolation. If the internal diversity part is retained, a handed Antenova Inversa is a candidate. Try the lower-BOM Ignion TRIO mXTEND only with a board-specific matching design and measured low-band efficiency. [SIMCom hardware guide, antenna interfaces](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/4998/SIM7600_Series_Hardware_Design.pdf) · [Inversa](https://www.antenova.com/inversa-l)

## LoRaWAN

The populated module interface is the module's antenna port. Keep its internal PA matching intact. Use a single selected radiator per prototype. Adjacent unpopulated copper patterns can load the working antenna. Test 867.1–867.9 MHz if used, 868.1/868.3/868.5 MHz, and the actual network's RX2, commonly 869.525 MHz. Sweep 863–870 MHz. [EU frequency plan](https://www.thethingsnetwork.org/docs/lorawan/frequency-plans/) · [SX1276 module](https://www.lcsc.com/product-detail/LoRa-Modules_Vollgo-SX1276S8S-T-X1_C718834.html)

| Candidate | Evaluation result | Geometry and decision |
|---|---|---|
| Antenova SR4I052 Velox | Approx. 72–74% in the 867–870 MHz portion of the graph, on 100 × 36 mm EVB | 35 × 8 × 0.9 mm, short edge, 35 × 9 mm all-layer copper clearance. First choice with enough edge available. [Datasheet](https://www.antenova.com/storage/media/documents/Velox-SR4I052-PS-2.01V3.pdf) |
| Johanson 0900AT43A0070001E | 48% average radiated efficiency on layout 2 across its specified band. Minimum return loss only 4 dB | 7 × 2 × 0.8 mm component but about 25 × 10 mm including radiating trace. Copy layout 2 and its 50 Ω feed from page 6. Test the reduced-area artwork separately, since Johanson reports lower efficiency. Best low-cost comparison. [Datasheet](https://www.johansontechnology.com/datasheets/antennas/0900AT43A0070.pdf) |
| Taoglas ILA.08 | Published table 42.57 / 46.47 / 44.57% at 863 / 868 / 870 MHz on 80 × 40 mm | 5 × 3 × 0.5 mm. Place at midpoint of a long edge and copy the matching traces and return path. It requires a different board placement. [Datasheet](https://www.taoglas.com/datasheets/ILA.08.pdf) |
| RainSun AN1603-868 | 10 MHz typical bandwidth, 0.5 dBi typical peak, VSWR 2 max. No comparable total-efficiency data located | 16 × 3 mm. Detailed reference uses 0.6 mm FR4. Narrow nominal bandwidth makes enclosure detuning consequential. Include a tuned rev2 sample. [RainSun](https://rainsun.com/rswordpress/wp-content/uploads/2022/10/RainSun-AN1603-868.pdf) |
| FXP890.07.0100C or a quarter-wave whip | Cabled control isolates PCB-layout effects. A free-space quarter-wave at 868 MHz is 86.3 mm | Fix flex and cable in their intended final orientation; use the whip as a repeatable vehicle reference. [Flex](https://www.digikey.co.uk/en/products/detail/taoglas-limited/FXP890-07-0100C/21704199) |

Interpolating the Velox fixture curve across the nine trial channels yields about 72–74%. The ILA.08 graph gives approximately 41–43%. Shifting the latter graph +5 MHz gives 31–37%, versus 37–41% for −5 MHz. Its datasheet table and graph differ by a few points; retain that uncertainty. The nominal 73% versus 46% corresponds to about 2.0 dB of mean radiated power on the respective fixtures. Keepouts and in-car polarisation could reverse a small margin. [Velox curve](https://media.soselectronic.com/KatList/Antenova/Velox-SR4I052.pdf) · [ILA.08 curve](https://www.taoglas.com/datasheets/ILA.08.pdf)

LTE B20 uplink reaches 862 MHz, just 5.1 MHz from 867.1. A 23 dBm LTE transmitter with 30 dB antenna isolation still delivers −7 dBm at the other port before filtering. This is an example for planning a blocking test. Measure packet error rate at a fixed weak LoRa input with LTE transmitting full uplink on B20 and B8. If necessary schedule LoRa receive windows or add a measured-selectivity filter. A test with idle LTE misses this mechanism.

## GNSS, Wi-Fi and BLE

Retain the 25 × 25 × 4 mm Molex 204286-0001 for a sky-facing dashboard. Molex specifies >70% total efficiency at 1561 and 1575 MHz and >75% at 1602 MHz. The old GPS1003 is linearly polarised and specified at 1575 MHz. The electronics and the later patch have different BeiDou capabilities. Tai-Saw specifies TA1175A insertion loss over 1574–1609 MHz, excluding B1I at 1561.098 MHz. The older Murata circuit likewise lacks a B1I passband guarantee. Verify exact modem firmware and its enabled constellations, and use a SAW explicitly specified at B1I, GPS L1 and GLONASS G1. Qualcomm B7560 is an electrical candidate; check its land pattern and blocker response before substitution. The existing BGA524N6 can be evaluated with the new filter. Determine pre-LNA insertion loss and blockers together. [Molex](https://www.molex.com/en-us/products/part-detail/2042860001) · [TA1175A](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/5378/TA1175A.pdf) · [B7560](https://www.mouser.com/datasheet/2/842/Qualcomm_B39162B7560P810-3387303.pdf)

Taoglas CGGBP.25.4.A.02 offers the same body envelope with single-pin feed. Its fixture gives 82%, 85%, 80% at 1561/1575/1602 MHz on a 70 × 70 mm board. Check the pin offset and adhesive before interchanging. GPDF254.A uses dual feeds and a quadrature coupler and costs more. Use the dual-feed board only if patch orientation performance warrants it. Keep continuous RF ground beneath the patch. Centre the patch below the open window and reserve a nonconductive clamp touching suitable edges only. Keep clear of dashboard metal, demister wires and metallised or heated glass areas where possible. Measure C/N0 per constellation with LTE on/off and lock the modems to the same sky/time for A/B. [CGGBP](https://www.taoglas.com/datasheets/CGGBP.25.4.A.02.pdf) · [GPDF254](https://www.taoglas.com/datasheets/GPDF254.A.pdf)

ESP32-S3-WROOM-1 provides the one shared antenna for Wi-Fi and BLE. Its antenna end overhangs the north edge in the mock. Keep the cable, interconnect and lid hardware away. Espressif recommends placement outside the host PCB, otherwise a minimum 15 mm clearance around the antenna. Reserve free volume above and beside the overhang. Compare installed throughput and BLE enquiry/connection success from outside both front doors. BLE RSSI alone is unsuitable to authorize entry. [Espressif](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/esp-hardware-design-guidelines-en-master-esp32s3.pdf)

## Offline iPhone access and through-windscreen range

The driver opens GoEV, selects the booking and presents the phone. Design the iOS app as an ISO 7816 NFC reader. Put a powered ISO-DEP target with a GoEV application identifier on the UI board. The phone remains the credential holder. Provision a device-bound private key and a short-lived, issuer-signed, vehicle-specific booking grant while online. When offline the box issues a fresh challenge, the app signs the challenge bound to the vehicle and booking, and the box verifies grant, signature, time window and replay state locally. Provide a trustworthy expiry clock through vehicle power loss, issuer trust anchors, key rollover and revocation synchronisation on reconnection. Offline revocation latency follows the grant lifetime. Test completion of the entire APDU exchange. Where physical cards are retained, switch back to reader mode for them and ensure polling yields to a phone's field.

For prototype work shortlist ST25R3916B (NFC-A card emulation plus reader mode). ST supplies a [Type 4A emulation demo](https://www.st.com/resource/en/user_manual/um3123-firmware-for-the-steval25r3916b-kit-stmicroelectronics.pdf) for the discovery kit. Test host-managed ISO-DEP target mode, SELECT AID and challenge/response timing using ST RFAL before a custom board spin. ST25R3920B is the automotive alternative; verify software feature coverage on the exact part. Keep transceiver and differential matching on the upper PCB, with a digital interconnect routed inward. The phone provides the RF field in the iOS app route. More box transmitter power helps when reading a card; tuning, return modulation and receiver performance matter in the phone-driven transaction. Core NFC requires appropriate app capability and AID declaration. The separate Apple car-key SE route in the UK requires a carmaker or agreement with one. Apple's HCE CardSession documentation specifies the EEA. [Apple reader API](https://developer.apple.com/documentation/CoreNFC/NFCTagReaderSession) · [Apple SE eligibility](https://developer.apple.com/support/nfc-se-platform/) · [CardSession](https://developer.apple.com/documentation/CoreNFC/CardSession) · [ST reader](https://www.st.com/en/nfc/st25r3916b.html) · [ST automotive](https://www.st.com/resource/en/datasheet/st25r3920b.pdf)

**5–10 cm is the main feasibility risk.** NFC Forum Release 15 specifies an operating volume up to 2 cm. A particular coil pair can communicate farther. No source establishes 5–10 cm across iPhone models, cases and windscreens. Position the UI coil close to, and preferably parallel with, the local glass, and mark where the top of the phone should go. A removable or tilted head can reduce the true coil-to-coil gap while leaving GNSS horizontal. Allow annular ferrite samples behind the loop, keeping the sky window open; choose a ferrite after measuring at 13.56 MHz. Route LED supply and return together in branches and break circumferential ground/metal loops. Keep the LED driver quiet during the transaction. [NFC Forum](https://nfc-forum.org/nfc-release-15) · [ST coil and matching guide](https://www.st.com/resource/en/application_note/an5276-antenna-design-for-st25r3916-st25r3917-and-st25r3920-devices-stmicroelectronics.pdf)

### Simulated coupling to the proposed stack

A magnetoquasistatic mesh model computes induced currents in a finite 150 × 124 mm ideal conductive base plane, with approximate short-edge RF cutbacks. It uses three circular copper centrelines of radii 47.25, 46.35 and 45.45 mm, 15 mm above the plane, and a single-turn 30 mm diameter phone proxy. This is a reciprocal small-signal calculation. Tilt and offset in the table are relative to the box, with gap measured between centres. The effective phone coil, ferrite, windshield coating, phone electronics, coil tuning, glass rake and demodulator thresholds need measured inputs.

| Gap | Coaxial mutual inductance in free space | With base ground | With base ground, 25 mm offset and 30° tilt |
|---|---|---|---|
| 50 mm | 8.75 nH | 5.39 nH | 2.84 nH |
| 75 mm | 4.06 nH | 2.35 nH | 1.33 nH |
| 100 mm | 2.09 nH | 1.14 nH | 0.70 nH |

At fixed drive current, induced voltage is proportional to mutual inductance. Doubling the gap from 50 to 100 mm costs about 13.5 dB in coaxial one-way voltage with the base present. At 50 mm the finite ground alone costs about 4.2 dB. The coaxial 50 mm result changes 0.6% between 24 × 20 and 36 × 30 meshes; this checks numerical convergence only. The simulation excludes matching networks, upper-board traces, magnetic losses and active load modulation. It produces no inferred iPhone read distance. The accompanying Python model runs with macOS Accelerate. If through-glass NFC fails at the required positions, app-initiated BLE with local credential verification remains a path to offline unlocking. It would change the proximity interaction and needs its own authorization and relay threat assessment.

## Mechanical handoff

Base_floorplan.kicad_pcb and UI_floorplan.kicad_pcb are editable outline and placement studies. F.Fab graphics indicate component and coil occupancy. Base rule areas reserve copper for the PA.26A and Velox; implement the final vendor feed, matching and antenna footprint on the selected variant. Both floorplans were successfully re-imported for STEP export.

The two STEP assemblies have the same origin, the centre of the base underside. Positive Z points towards the sky. Units are mm. The seated components, coil turns, LED envelopes, upper board and spacers are separate solids. The three coil arcs represent winding occupancy. Inter-turn connections, terminal routing, board connector, clamp, antenna pins and enclosure remain mechanical/electrical design work. The top board is level for the baseline; tilt is a test-fixture adjustment.

| Item | Position / envelope |
|---|---|
| Base PCB | 150 × 124 × 1.6. Occupied plan incl. north overhang 150 × 130.5. Proposed prototype envelope, larger than rev2. |
| Upper PCB | Ø100 × 1.0, 56 × 56 central aperture. Underside Z15.6, upper surface Z16.6. Three Ø2.5 upper mounting bores at (0,−35), (+32,+17), (−32,+17). Polymer spacers, 14 mm clear gap. |
| NFC / UI | Ø95 three-turn winding, 0.5 mm width, 0.4 mm gap in mock. 16 LED envelopes at radius 42; maximum nominal component Z17.6. New diffuser needed; rev2 LEDs were farther out. |
| PA.26A / Velox | Centred at (−72.5,0) and (+71,0), long axes along Y. Upper board's nearest edge is 20 mm inboard of the PA.26A body. Keep metal fasteners and shielding out of this space. |
| Radtenna alternative | West-edge volume proposed at (−71,0), with nominal Z1.6 to 17.6. Confirm true body and reverse-side leads before assigning wall, lid and bottom clearances. |
| WROOM-1 | Envelope centred at (0,+55.75). North tip at +68.5. Use actual manufacturer land pattern for the overhang/feed boundary. |
| GNSS | Centred at (0,0), top Z5.6. Geometric clearance to square cutout is 15.5 mm each side. Keep the ground under the patch; keep the aperture and material above it RF-transparent. |
| Base mounting | Three Ø3.6 holes copied from rev2 at (−43,0), (+36.5,+23.2), (+36.5,−23.2). Start with polymer hardware near the coil. The other rev2 cutouts are absent. |

Allow at least 3 mm from the PA.26A body to housing; account for sidewall and tolerance in addition to the occupied dimensions. Verify connector access, underside pin protrusion, screw heads and creepage to dashboard metal. The models reserve no production modem or harness envelope. If space is constrained, a smaller base with separately mounted LTE or LoRa flex is preferable to placing conductive UI copper directly over their reference keepouts. A thin glass-facing NFC daughterboard on a short digital cable is another mechanical option.

## Purchasing evidence

Public distributor pages consulted on 22 November 2026. Counts are the inventory displayed in the cited snapshots, some cached weeks or months earlier. They indicate prototype sourcing routes and are not a live allocation or lead-time commitment. UK unit prices below are for one unless specified. Rows marked direct or unconfirmed should not be counted as available stock.

| System | Part | Distributor / observed stock | Displayed price or qualification |
|---|---|---|---|
| LTE direct | Radtenna BM-02007 | No verified stocked distributor | Approx. US$1 from project brief. Obtain dated quote, MOQ, current drawing and R3 fixture data from [Radtenna](https://radtenna.com/). |
| LTE main | Taoglas PA.26A | [DigiKey UK](https://www.digikey.co.uk/en/products/detail/taoglas-limited/PA-26A/7793507), 5,161 | £5.94, £4.499 at 100 |
| LTE main control | RainSun MD1506 / C239245 | [LCSC](https://www.lcsc.com/product-image/C239245.html?whichImg=pcb), 1,637 | Confirm suffix against MD1506-12N and packing |
| LTE tunable | Ignion NN03-310 | [DigiKey UK](https://www.digikey.co.uk/en/products/detail/ignion/NN03-310/10108253), 54,426 | £1.92, £1.438 at 100, matching additional |
| LTE AUX | Antenova SR4L034-R | [Mouser UK](https://www.mouser.co.uk/ProductDetail/Antenova/SR4L034-R?qs=y6ZabgHbY%252BxUdkbtbO7QXg%3D%3D), 6,979 | £2.30, £1.67 at 100 |
| LTE flex control | Abracon AANI-FB-0173-1 | [DigiKey UK](https://www.digikey.co.uk/en/products/detail/abracon-llc/AANI-FB-0173-1/26816838), 790 in recent index | MHF1 cable; evaluate taped to production wall |
| EU868 | Antenova SR4I052 | [Mouser UK](https://www.mouser.co.uk/en/ProductDetail/Antenova/SR4I052?qs=y6ZabgHbY%252BxNy8xWjcf7JA%3D%3D), 138; [DigiKey UK](https://www.digikey.co.uk/en/products/detail/antenova/SR4I052/9652903), 3,636 | £1.69 each at both displayed listings. SR4I052-EVB-1 [fixture](https://www.digikey.com/en/products/detail/antenova/SR4I052-EVB-1/9652901) displayed 2. |
| EU868 low cost | Johanson 0900AT43A0070001E | [Mouser UK](https://www.mouser.co.uk/en/ProductDetail/Johanson-Technology/0900AT43A0070001E?qs=jRuttqqUwMSJmYyQt2zAdw%3D%3D), 3,880 | £0.791, £0.588 at 100. Ask for 0900AT43A0070-EB2SMA. |
| EU868 compact | Taoglas ILA.08 | [DigiKey UK](https://www.digikey.co.uk/en/products/detail/taoglas-limited/ILA-08/6820654), 5,706 in recent index | Available cut tape; use ILAD.08 board as reference |
| EU868 incumbent | RainSun AN1603-868 | [LCSC](https://www.lcsc.com/brand/543-1158.html), 2,304 | C115720 |
| EU868 flex / external controls | Taoglas FXP890.07.0100C; RF Solutions FLEXI-SMA-868 | [DigiKey UK](https://www.digikey.co.uk/en/products/detail/taoglas-limited/FXP890-07-0100C/21704199), 197; [Farnell UK](https://uk.farnell.com/rf-solutions/flexi-sma-868/antenna-1-4-wave-whip-sma-868mhz/dp/1304037), 78 | Flex for enclosed alternate, whip for vehicle reference |
| GNSS incumbent | Molex 204286-0001 | [Mouser UK](https://www.mouser.co.uk/en/ProductDetail/Molex/204286-0001?qs=EU6FO9ffTwd9pdymcuGyFA%3D%3D), 15,463 | £2.37, £1.51 at 100 |
| GNSS single feed | Taoglas CGGBP.25.4.A.02 | [DigiKey](https://www.digikey.com/en/products/detail/taoglas-limited/CGGBP-25-4-A-02/4965527), 7,524 | US$6.67 |
| GNSS dual feed | Taoglas GPDF254.A | [Mouser UK](https://www.mouser.co.uk/en/ProductDetail/Taoglas/GPDF254.A?qs=IS%252B4QmGtzzoeTtXGJUg55g%3D%3D), 136 | £14.63, hybrid coupler additional |
| NFC development | ST X-NUCLEO-NFC08A1 or STEVAL-25R3916B | [Farnell expansion board](https://uk.farnell.com/stmicroelectronics/x-nucleo-nfc08a1/expansion-board-nfc-card-reader/dp/4458495), 116; [discovery kit](https://uk.farnell.com/stmicroelectronics/steval-25r3916b/discovery-kit-nfc-emvco-reader/dp/4458492), 23 | £29.23 expansion board or £78.02 kit |

## Bench and vehicle decision

1. Establish rev2 performance with the factory antennas and separately selected external references on the same car and SIM. Verify which GNSS filter is fitted. For LoRa, use known gateway location, channel plan, spreading factor, bandwidth, TX power and packet counts; disable adaptive data-rate changes during comparisons.
2. Build the cheapest feasibility jig first: full-size UI loop, NFC evaluation board, 150 × 124 mm copper backing, production-type window glass or actual vehicle, and spaced nonconductive mounts. Try 5/10/15/20 mm board spacing and annular ferrite. Measure loaded L, resistance, Q and resonance, tune in the assembled state, and test both reader and target modes. Compare 50/75/100 mm centre spacing, parallel and actual rake, ±25 mm offset, multiple iPhone generations/cases and both hands.
3. Suggested access gate for review: at least 95 complete authenticated transactions per 100 attempts within 2 s at each required distance on each representative phone/glass combination, with both devices offline. Report each condition separately. If 100 mm is mandatory, failure there blocks a range claim even when 50 mm passes. Test expired grants, incorrect vehicle, restored power, offline clock and replay rejection.
4. Build same-outline LTE A/B boards with complete tuning networks and separate EU868 variants. Use a port-calibrated VNA or de-embed the pigtail. Measure complex S11 before fitting UI, with UI, lid, harness and in the car. Record all antenna-pair S21 with unused ports terminated, particularly LTE/LoRa, LTE/GNSS and main/AUX. Compare final matched S11 to supplier curves. Loss can improve return loss while reducing radiation.
5. Measure total efficiency or TRP/TIS with full electronics and harness in a chamber; rotate to acquire horizon and upper-hemisphere cuts. Suggested B3 target for the enclosed demonstrator: ≥40% total efficiency on both UL and DL, then assess the in-car heading distribution against rev2 and a reference flex. Use actual operator sensitivity/transaction success to set final thresholds. Recheck B20 UL/DL separately. For EU868, target ≥40% across working channels and rank by packet error rate at a fixed weak signal. These are proposed engineering gates.
6. With LTE uplink active, measure GNSS C/N0 by constellation, cold TTFF and LoRa sensitivity. Repeat with LED PWM at worst brightness pattern, Wi-Fi busy, NFC polling, and vehicle DC/DC operating. Alternate A/B runs at the same Scilly pickup bays. Include failed fixes, attach timeouts and packet retries in the results.
7. For installed 3D full-wave work obtain supplier antenna CAD/materials or validated broadband multiport/field models, connector and dielectric stack, PCB net/plane artwork, ferrite complex permeability, enclosure plastic, glass/coating and representative vehicle mounting geometry. Validate a simulation against each vendor fixture before fitting the complete stack. An isolated one-port S1P reproduces port impedance only. This study supplies fixture-curve perturbations and a finite-ground NFC solver; installed LTE/LoRa gain, efficiency, isolation and absolute phone read range remain unverified.
