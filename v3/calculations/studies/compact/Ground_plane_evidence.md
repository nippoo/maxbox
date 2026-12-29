# Compact ScillyBox • mechanical handoff
22 November 2026. Replaces the 150 × 124 mm proposal for mechanical exploration.

| Item | Proposed geometry |
|---|---|
| Base | 120 × 80 × 1.6 mm, R6. X/Y origin at centre. Four proposed Ø3.2 mounts at (±42, ±35). Use polymer fixtures during evaluation. |
| Upper board | 80 × 64 × 1 mm, R8, centred 6 mm east of the base centre. Proposed case-supported perimeter clips. Underside Z15.6, upper face Z16.6, nominal LED tops Z17.6. |
| NFC / UI | Outer winding centreline 76 × 60 mm, R6. Three turns, 0.5 mm trace, 0.4 mm gap. 16 LED envelopes; aperture 39 × 39 mm R4 aligned over the patch. CAD shows open winding envelopes for mechanical use; terminal routing and matching remain to be designed. |
| Occupied envelope | 120 × 86.5 mm including the ESP antenna beyond the north edge; add enclosure walls, antenna-to-plastic spacing and connector access. Board and hole geometry are new. |

### Ground-plane evidence and checks

**LTE.** Taoglas sections 6.5–6.7 show a 109.2 × 40 mm board with a 97 mm ground-plane length. The pad-to-ground clearance is 5 mm on all copper layers; section 1 recommends 20 mm to nearby metal components and 3 mm to the enclosure. The floorplan reserves 12.2 mm at the west end (109.2 minus 97), across a 40 mm width. It leaves 98.8 mm of nominal centreline ground span before the opposite 9 mm LoRa clearance. Upper substrate starts 21 mm inboard of the LTE body. These are layout reservations; control the final pad-to-ground distance with the manufacturer footprint and include inner-plane edge clearances when routing. The shared plane is wider, and has a second radiator and wiring. Compare B3 and B20 against the evaluation board with the assembled lid and upper board. [Taoglas PA.26A](https://www.taoglas.com/datasheets/PA.26A.pdf)

**EU868.** Antenova reports its data on a 100 × 36 mm EVB, specifies 35 × 9 mm all-layer clearance with only feed connections and antenna pads permitted, and recommends the shortest edge and a stitched, grounded four-layer board. Use the east edge. The board includes an inner ground zone and named keepouts for placement work. At electrical layout signoff exclude unrelated tracks and pads from these regions and replace the mock envelopes with vendor footprints. Check EU868 efficiency and LTE-on receiver desensitisation in the common chassis. [Velox sections 6 and 11](https://www.antenova.com/storage/media/documents/Velox-SR4I052-PS-2.01V3_69988e93f06c97.67571202.pdf)

**GNSS.** Molex AS-2042860001 sections 4.1–4.2 compare three patch locations and five plane sizes. Molex recommends a central patch on a 70 × 70 mm plane. The drawing and KiCad user layer mark that square. The four mounting holes and both edge clearances are outside it. Retain continuous inner ground except for necessary feed/pad clearances; the upper aperture does not cut the base. Copper beyond the square still contributes to antenna behaviour. Compare C/N0 by constellation with the UI installed. [Molex application specification](https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/applicationspecificationspdf/204/204286/2042860001-AS.pdf)

**Wi-Fi / Bluetooth.** Espressif recommends the module antenna project beyond the host board with the feed point close to the edge. The mock allocates 6.5 mm overhang. Maintain clearance in three dimensions to plastic fixtures, UI copper, wiring and mounting metal. [ESP32-S3 hardware design guidelines](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html)

**Radtenna.** Local BM-02007 report RL/2025/36 describes a Rev 1 development board. The separate R3 Gerber BoardOutline measures 54 × 131 mm. The compact STEP shows a 54 × 8 × 16 mm space reservation only. Keep the R3 coupon as a reference; its counterpoise geometry and measured Rev 1 efficiency do not validate the compact layout. Obtain Radtenna's compact-host artwork or tune and measure B3/B20 with the actual two-board stack.

**NFC.** The rounded-rectangle model uses the earlier finite-sheet solver with the proposed corner radii, west/east counterpoise clearances and a 15 mm coil-to-plane spacing. A 30 mm equivalent phone coil is centred on the upper winding. On the finest mesh, mutual inductance with the base present is approximately 5.0 / 2.0 / 0.93 nH at 50 / 75 / 100 mm. Previous round design: 5.39 / 2.35 / 1.14 nH. These compare induced voltage at equal coil current. Validate matching, load modulation and authenticated app transactions on actual iPhones through representative windscreens. The model omits ferrites and devices; it supplies no absolute read range.

The rounded boards were independently imported by KiCad for STEP export. Scope is antenna and UI packaging. Electronics placement, connector clearance and final enclosure fit remain open.
