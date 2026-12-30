# MaxBox v3 checklist

## JLCPCB submission

- [x] Submit both boards for quotation and preserve the [uploaded files and draft settings](release/submitted-2026-12-30/).
- [ ] Confirm via fill and capping with JLCPCB, including the plated 0.20 mm component drills under AE3, U3 and U4.
- [ ] Check the placement proof for D17 cathode on pad 1 and Q5 source and tab on ground.

## Design changes

- [ ] Verify the main JLC04161H-7628 and nominal 1.0 mm UI constructions independently against the supplier order.
- [ ] Review the [NFC calculation](calculations/NFC_75x68_calculation.md) and record assembled coil inductance, Q and phone range.
- [ ] Follow the [assembly notes](docs/ScillyBox-Rev3-assembly.md) for component options and mechanical fit.

## Before ordering

- [ ] Check board markings, title blocks, connectors and mechanical fit.
- [ ] Confirm the stackup, via process, copper, finish and impedance with the supplier.
- [ ] Verify manufacturing.yaml against the PCB, rules and order selections.
- [x] Verify used library IDs and assigned model references with isolated KiCad settings.
- [ ] Review alternate pad layouts and physically check model fit.
- [x] Run ERC and DRC and compare baseline errors.
- [ ] Review stroke thickness on the main board back silkscreen date.
- [ ] Review BOM, DNP parts, availability, substitutions and placement orientation.
- [ ] Inspect Gerbers, drill files and board outlines.
- [ ] Preserve the approved package, order settings and compatible firmware revision.

## Bring-up

- [ ] Record inspection and test results in testing/.
- [ ] Add any changes for the next spin to its TODO.md.
