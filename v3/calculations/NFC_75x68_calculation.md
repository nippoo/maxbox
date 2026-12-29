# ScillyBox Rev3 NFC winding

AE1 uses three turns on F.Cu. The track widens from the existing terminal and via positions into the main winding. The LED positions and winding terminals retain their original coordinates. The inner terminal exits straight before branching towards R92.

| Dimension | CAD geometry |
| --- | --- |
| Outer turn, measured on the centreline | 75.00 × 68.00 mm, 6.00 mm corner radius |
| Nominal outer copper envelope | 75.75 × 68.75 mm |
| Main winding trace / gap / pitch | 0.75 / 0.75 / 1.50 mm |
| Terminal neck trace / gap | 0.50 / 0.40 mm, with an 8 mm linear transition on each side |
| Copper thickness | 35 µm, covered by solder mask |
| Centreline length | 799.98 mm |

## Electrical calculation

The design targets the populated 56 pF series capacitors C112/C113 and 51 pF shunt capacitor C118. In the project's PN7161 differential model, the closest approach to 16 Ω at 13.56 MHz occurs at 1.667 µH. The model uses 160 nH and 750 pF in each EMC branch, 2.7 Ω damping on each side, 1.5 Ω effective winding series resistance, 5 pF lumped parasitic capacitance and filter Q of 45. RF resistance includes frequency-dependent losses. The calculated DC value from copper length, local width, thickness and 20 °C resistivity is 0.54 Ω.

The free-space estimate is **1.77 µH**. The calculation integrates the actual straight and rounded winding segments, including both terminal tapers, using a regularised Neumann integral with 0.075 mm maximum element length. The geometric mean distance for a rectangular copper strip is approximated by 0.2235 times the sum of its width and thickness. A uniform-width rounded rectangle with the same outer dimensions, three turns and 1.50 mm pitch gave 1.763 µH and 0.524 Ω DC in free space, before adding leads back to the existing feed points. The 0.5% inductance difference provides little basis for moving the terminals.

| Sheet-model mesh pitch | Estimated inductance with boards stacked |
| --- | --- |
| 3.0 mm | 1.664 µH |
| 2.0 mm | 1.658 µH |
| 1.5 mm | 1.658 µH |

The finite-sheet approximation solves induced currents on square cells sampled from the actual filled UI In2.Cu and main In1.Cu shapes, at model separations of 0.77 and 15.30 mm from the winding. The 1.5 mm result gives **15.3 + j1.6 Ω differential** in the existing matching model. The spread between mesh pitches measures numerical sensitivity only. Real copper losses, the other conductor layers, component metallisation, dielectric loading and the windscreen can change the assembled result. Measure the isolated coil inductance and Q at 13.56 MHz with both boards fitted before finalising matching values. Then confirm phone range in the installed orientation. [NXP AN13219, antenna design and matching](https://www.nxp.com/docs/en/application-note/AN13219.pdf)

## Ground and radio clearances

All four UI copper layers have a plane-pour keepout. The minimum lateral separation from winding copper to filled UI ground is 3.10 mm at the southwest LED driver, up from 0.65 mm. At the side and bottom midpoints, the east and south In2.Cu clearances are 10.25 and 4.37 mm respectively. The west midpoint has 3.75 mm to retain the return path beside the GPS opening. [TI SLOA241C, coil spacing](https://www.ti.com/lit/an/sloa241c/sloa241c.pdf)

| Main-board feature | Shortest XY distance from winding copper |
| --- | --- |
| PA.26A metal-exclusion boundary | 0.34 mm beyond the boundary |
| ILA.08 component-clearance boundary | 1.95 mm beyond the boundary |
| ESP32 antenna air-pocket boundary | 4.33 mm beyond the boundary |
| GNSS ceramic outline | 14.25 mm |

The LTE-facing edge now runs straight to the fillet at the mounting ear. Removing the jog took away 2.92 mm² of laminate. The mounting envelope is still 94 × 94 mm and the GNSS opening is still 39 × 39 mm. These are mechanical clearance checks. Installed radiation efficiency, pattern and NFC read range require RF measurements. [Taoglas PA.26A](https://www.taoglas.com/datasheets/PA.26A.pdf) · [Taoglas ILA.08](https://www.taoglas.com/datasheets/ILA.08.pdf) · [Espressif ESP32-S3 antenna placement](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html)
