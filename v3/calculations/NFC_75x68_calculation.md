# ScillyBox Rev3 NFC winding

AE1 is a three-turn spiral on F.Cu. The top edge is straight except for two short diagonal transitions between turns above the matching network. The LEDs, board outline and GNSS opening retain their positions. The outer feed drops straight to R91 on B.Cu. The inner terminal is offset to the left so the path to R92 has the same length and via count without a meander.

| Dimension | CAD geometry |
| --- | --- |
| Outer turn, measured on the centreline | 75.00 × 68.00 mm, 6.00 mm corner radius |
| Nominal outer copper envelope | 75.75 × 68.75 mm |
| Main winding trace / gap / pitch | 0.75 / 0.75 / 1.50 mm |
| Feed width / via land / drill | 0.50 / 0.45 / 0.30 mm |
| Copper thickness | 35 µm, covered by solder mask |
| Centreline length | 793.78 mm |

## Balanced routing

The network is mirrored about X = 169.25 mm between D3 and D4. AE1 terminals 1 and 2 are at (170.100, 66.650) and (164.521, 69.650) mm in KiCad. Each feed has 5.23 mm on B.Cu and 1.15 mm on F.Cu. Each previously ran 15.428 mm in total.

| Routed section | TX1 side (mm) | TX2 side (mm) | Through vias per side |
| --- | ---: | ---: | ---: |
| U9 pins 21 / 19 to L10 / L11 | 9.194 | 9.194 | 1 |
| L10 / L11 to C112 / C113 | 1.385 | 1.385 | 0 |
| C112 / C113 to R91 / R92 | 3.055 | 3.055 | 0 |
| R91 / R92 to AE1 terminals 1 / 2 | 6.380 | 6.380 | 2 |
| **Total per arm** | **20.014** | **20.014** | **3** |

Lengths follow the KiCad track centrelines between pad centres, excluding via barrels and component bodies. Totals use unrounded lengths. The RX taps from the filter nodes through R93/R94 and C116/C117 to U9 each have 15.492 mm of trace. The ANT paths from the coil-side resistor pads through C122/C123 to U9 each have 19.972 mm. The chip escapes and winding terminals differ in shape and layer exposure. Equal routed lengths and via counts do not establish electrical balance, sensitivity or emissions.

C114 and C115 each return to both inner ground planes through a straight 0.805 mm track, 0.45 mm wide. The via centres are at (172.780, 78.035) and (165.720, 78.035) mm. The nominal clearance from each drill edge to its filter pad is 0.345 mm.

## Calculated match at 13.56 MHz

Keep the fitted 56 pF series capacitors C112/C113 and 51 pF differential shunt C118 for prototype testing. Leave C134–C136 open. The nominal solution for 16 + j0 Ω is 56.27 pF per leg and 51.34 pF across the pair. The 250 V, ±1% Murata GQM1875C2E510FB12D uses 0603 lands at C118. The enlarged footprint changes the local matching traces symmetrically and leaves the winding, feeds and ground fills unchanged. The model uses ideal matching capacitors. Verify the installed match and RF voltage and temperature at C118 at full drive.

All three calculations use the same model, aligned board fills and 1.5 mm mesh. The last two share the same straightened winding and feeds. The input impedance includes both feeds and their four vias between the coil-side pads of R91 and R92. The winding-only rows stop at AE1's terminals and describe partial inductances.

| Quantity | Earlier tapered winding | Straightened, previous ground | Straightened, revised ground |
| --- | ---: | ---: | ---: |
| Winding length | 799.98 mm | 793.78 mm | 793.78 mm |
| Winding DC resistance at 20 °C | 0.538 Ω | 0.521 Ω | 0.521 Ω |
| Winding alone, free space | 1.7716 µH | 1.7498 µH | 1.7498 µH |
| Winding alone, stacked | 1.6641 µH | 1.6426 µH | 1.6401 µH |
| Winding and feeds, free space | 1.7830 µH | 1.7683 µH | 1.7683 µH |
| Winding and feeds, stacked | 1.6752 µH | 1.6605 µH | 1.6579 µH |
| Differential TX load with fitted values | 16.40 − j1.65 Ω | 15.49 + j1.26 Ω | 15.23 + j1.70 Ω |
| S11 relative to 16 Ω | −25.6 dB | −27.3 dB | −24.5 dB |

The ground revision lowers the predicted stacked inductance by 2.6 nH (0.16%) at the nominal mesh pitch. Calculated optimal capacitance rises by 0.10 pF per series leg and 0.09 pF across the pair. This comparison estimates the magnetic effect of the filled planes. Changes in electric coupling to nearby traces and outer pours are outside the model.

### Method and limits

The regularised Neumann integral uses the KiCad centreline segments, elements up to 0.075 mm long, copper thickness 35 µm and strip smoothing distance 0.2235 × (width + thickness). The via model uses 0.9862 mm between outer copper midplanes and a 0.19 mm effective radius. Self and mutual terms include the feeds in their actual current directions. The input network uses the project's differential PN7161 model with 160 nH (Q 45) and 750 pF per EMC branch, 2.7 Ω damping per leg, 1.5 Ω assumed winding RF resistance and 5 pF total effective parasitic capacitance. RX loading matches the archived AC deck. The model assumes an unloaded assembly with no tag.

Finite lossless sheets approximate the UI and main In1.Cu ground fills 0.2355 and 15.94 mm below the winding, assuming a 14.65 mm board gap. Both boards use their shared mounting coordinates. Each included cell has nine points in the fill (centre and a 0.9-pitch square sampled at corners and edge midpoints). The following estimates include the feeds.

| Mesh pitch | Earlier tapered | Previous ground | Revised ground |
| --- | ---: | ---: | ---: |
| 3.00 mm | 1.6733 µH | 1.6572 µH | 1.6552 µH |
| 2.00 mm | 1.6740 µH | 1.6587 µH | 1.6573 µH |
| 1.50 mm | 1.6752 µH | 1.6605 µH | 1.6579 µH |
| 1.25 mm | 1.6720 µH | 1.6569 µH | 1.6548 µH |

The absolute match is sensitive to the treatment of gaps in the ground. Including cells by centre alone can bridge openings, while requiring all nine points can omit narrow copper. At 1.5 mm pitch the centre-only test gives 1.6034, 1.5882 and 1.5840 µH respectively. Mesh spread is not an accuracy bound. Other copper layers, component metal, housing, glass, dielectric loading and changes in effective parasitics are omitted.

For comparison, the [archived report](NFC-Matching/NFC-matching.pdf#page=2), [AC deck](NFC-Matching/PN7161-matching.cir) and [calculated S1P](NFC-Matching/PN7161-TX-differential.s1p) used an earlier winding model at 1.662 µH without explicit routed feeds. They are historical simulations. The earlier 1.763 µH regular-rectangle estimate omitted the actual terminal geometry.

For bring-up, isolate the coil and feeds at R91/R92, disconnect the ANT detector taps for an unloaded measurement, and measure L, RF resistance and Q at 13.56 MHz with the boards and enclosure fitted. Restore the taps and matching network, leave U9 unpowered, and check the differential impedance at TX1–TX2. Tune as needed, then check transactions through the intended windscreen and verify emissions. [NXP AN13219](https://www.nxp.com/docs/en/application-note/AN13219.pdf)

## Ground and radio clearances

The eastern pour boundary moved outward locally and D8’s three cathode traces moved inward. Both inner planes now cover the SDA and SCL centrelines except at local via clearances. D8’s combined trace length outside the adjacent ground fill fell from 122.0 to 35.7 mm, excluding the immediate area around transitions. Parts of the LED wiring remain outside the planes to preserve the winding clearance.

All four UI copper layers have a plane-pour keepout. The minimum lateral separation from winding copper to filled UI ground is 3.10 mm at the southwest LED driver, up from 0.65 mm. At the side and bottom midpoints, the east and south In2.Cu clearances are 8.70 and 4.37 mm respectively. The west midpoint has 3.75 mm to retain the return path beside the GPS opening. [TI SLOA241C, coil spacing](https://www.ti.com/lit/an/sloa241c/sloa241c.pdf)

| Main-board feature | Shortest XY distance from winding copper |
| --- | --- |
| PA.26A metal-exclusion boundary | 0.34 mm beyond the boundary |
| ILA.08 component-clearance boundary | 1.95 mm beyond the boundary |
| ESP32 antenna air-pocket boundary | 4.33 mm beyond the boundary |
| GNSS ceramic outline | 14.25 mm |

The LTE-facing edge now runs straight to the fillet at the mounting ear. Removing the jog took away 2.92 mm² of laminate. The mounting envelope is still 94 × 94 mm and the GNSS opening is still 39 × 39 mm. These are mechanical clearance checks. Installed radiation efficiency, pattern and NFC read range require RF measurements. [Taoglas PA.26A](https://www.taoglas.com/datasheets/PA.26A.pdf) · [Taoglas ILA.08](https://www.taoglas.com/datasheets/ILA.08.pdf) · [Espressif ESP32-S3 antenna placement](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html)
