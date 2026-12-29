# ScillyBox rev3 mechanical handoff

All dimensions are millimetres. View from the windscreen, +X east, +Y north, Z0 at the base underside. Both KiCad files share the same XY origin. The STEP has both boards in their assembled positions. Module solids are body envelopes. The coordinates below refer to body centres rather than ECAD footprint origins.

| Part | Centre X, Y | Size X × Y | Z interval |
|---|---:|---:|---:|
| Base PCB, R6 | 0, 0 | 120 × 98 | 0 to 1.6 |
| PA.26A, LTE main | −55.8, 0 | 5 × 35 | 1.6 to 7.6 |
| ILA.08, EU868 | 0, 47.18 | 5 × 3 | 1.6 to 2.1 |
| CGGBP.25.4.A.02, sky-facing | 0, 0 | 25 × 25 | 1.6 to 5.6 |
| GNSS SAW/LNA component allowance on underside | −2, −4 | 9 × 6 | −1.5 to 0 |
| RAK3172-8-SM-NI | 0, 25 | 15 × 15.5 | 1.6 to 5.1 |
| A7672E-FASE, U10 | −17, −32 | 24 × 24 | 1.6 to 4.0 |
| ESP32-S3-WROOM-1, antenna at east end | 53.75, 8 | 25.5 × 18 | 1.6 to 4.8 |
| UI PCB, R8 | 6, 0 | 76 × 64 | 15.6 to 16.6 |
| UI opening, R4 | 0, 0 | 39 × 39 | Through UI |
| NFC reader and matching allowance, underside of UI | 28, 0 | 12 × 12 | 13.6 to 15.6 |
| 16 RGB LED envelopes | Around perimeter | 2.7 × 2.7 each | 16.6 to 17.6 |

## Housing interfaces

The base has four proposed Ø3.2 holes at X ±43, Y ±41. Use polymer mounts, support the upper board on dielectric case clips, and keep metal inserts, cables and conductive coatings clear of the antenna regions. The UI loop has three rounded rectangular turn envelopes, outer centreline 72 × 60 R6, 0.5 trace and 0.4 gap. Reserve the east underside area for a reader and matching components. Final reader selection, spiral connections, LED routing, clip profiles and inter-board connector remain open. The loop copper is 15 mm above the base top. Check NFC tuning and authenticated taps at 50–100 mm through the intended windscreen.

The patch has 7 mm lateral clearance to the UI opening on every side and 10 mm from ceramic top to UI underside. Use perimeter retention and keep the area above its metallised face clear. The component envelope is X −60 to +66.5, Y −49 to +49 and Z −1.5 to +17.6. Allow extra space for solder joints, tolerances, plugs, cable bends, case ribs and installation. At the LTE antenna the west inner wall must be at or beyond X −61.3 for the 3 mm side clearance; a west wall at X −64 gives 5.7 mm. Allow the same minimum in Z near this radiator. Keep vehicle harness and other circuit placement outside the LTE metal exclusion.

## Manufacturer geometry and implementation

| Item | Geometry carried into this mock | Electrical-layout dependency |
|---|---|---|
| PA.26A | West short edge. 12.2 mm end clearance derived from 109.2 − 97 in figs. 6.6–6.7. Nominal 107.8 mm from the plane boundary to the east edge. At least 21.3 mm lateral spacing to the SIM shield and upper substrate. | Fig. 6.5 calls for 5 mm between mechanical pads and ground on every layer, except the feed and specified antenna ground connections. Copy the pad geometry, prescribed ground return and local inductor from figs. 6.5–6.9. Use 8.7 nH shunt and 0 Ω series as EVB starting values. The common board has a much wider ground than Taoglas's 40 mm board. |
| ILA.08 | Midpoint of base long edge. Body outer edge 0.32 mm inboard as a placement allowance. The mock reserves the 23.4 × 6.8 mm asymmetric reference region and a 10 mm margin around the body, clipped at the board edge. The inward limit is Y +35.68. An 80 × 40 mm reference-board area fits about the feed at the north edge. | Fig. 4.2 specifies individual feed and tuning trace geometry. Fig. 4.5 shows the stepped copper clearance and describes a 10 mm surrounding extent. The rectangular rule areas protect space during placement. Replace them with the exact vendor artwork, preserving the drawn local copper and vias before routing. The reference matching network has C1 3.3 pF, C2 3.9 pF, C3 22 pF, C4 1.6 pF, C5 open, L1 4.3 nH. Connect RAK pad 12 to that network using 50 Ω. |
| CGGBP.25.4.A.02 | Patch centred on base and on 70 × 70 mm inner ground. The square spans ±35 in both axes. The GNSS plane clears the LoRa margin by 0.68 mm. Mounts and edge antenna clearances are outside it. | Local exception at the feed, nominal Ø1.1 NPTH at (−1.5, +3.6), soldered from below. Taoglas fig. 4.3 gives both circular clearance guidance and a dimensioned bottom launch. CAD uses enclosing clearances. Finalise the pad offset, trace opening, stitching and through-board pin against the manufacturer's footprint. Verify front-end bandwidth through BeiDou B1I. |
| ESP32-S3-WROOM-1 | Integral antenna extends 6.5 mm past the east edge, 16 mm horizontally from the nearest upper-board edge. | Keep the antenna end facing out. Clear wiring, enclosure hardware and metal from its near field. Maintain the rev2 module land pattern and centre-pad grounding when orienting the real part. |
| A7672E-FASE | U10 has a 24 × 24 mm body, nominal height 2.4 mm. The base placement includes the numbered lands, stencil apertures and local copper restrictions. | Route separate 50 Ω feeds from pad 60 to LTE main and pad 90 to the GNSS front end. Keep the GNSS supply trace short and at least 0.3 mm wide. |

### What the dimensions establish

The 98 mm depth follows from the centred GNSS plane and the conservative ILA margin. The nominal minimum for that construction is twice (35 + 10 + 3 + 0.32) = 96.64 mm. Rounding to 98 gives the 0.68 mm margin at each half-depth. A different antenna position or confirmed narrower production clearance could permit a smaller enclosure. Each supplier measured its antenna on a separate fixture; one multi-radio ground plane and a second PCB change the boundary conditions. Measure installed LTE B3 uplink and downlink performance, EU868 efficiency and LTE-on receiver desensitisation, GNSS C/N₀, and NFC range before freezing enclosure tooling.

KiCad F.Fab carries body envelopes; B.Fab carries underside reservations. User drawings mark the central ground area, UI projection and antenna regions. The inner GND zone is filled. The boards are placement drawings. Final vendor land patterns, netlist, feed routing, RF return vias, electrical DRC and antenna matching remain electrical-design tasks. The STEP omits solder fillets, actual connector latch and production clamp.

### Source drawings

- [Taoglas PA.26A, rev I, sections 1 and 6](https://www.taoglas.com/datasheets/PA.26A.pdf)
- [Taoglas ILA.08, rev E, section 4](https://www.taoglas.com/datasheets/ILA.08.pdf)
- [Taoglas CGGBP.25.4.A.02, rev G, sections 3–4](https://www.taoglas.com/datasheets/CGGBP.25.4.A.02.pdf)
- [Espressif module positioning](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html)
- [RAK3172 manufacturer datasheets](https://downloads.rakwireless.com/LoRa/RAK3172/Datasheet/)
- [SIMCom A7672X hardware design V1.10, figures 2, 4, 5, 30 and 34](https://www.rbtronic.com.ua/simcom/LTE/A7672/A7672X%20Series_Hardware_Design_V1.10%20%20.pdf)
