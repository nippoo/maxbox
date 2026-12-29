# Working in this project

- Read the project's README, the selected revision's TODO.md and revision.yaml, and each affected manufacturing.yaml before changing hardware. Work on an in-development revision only.
- Keep research, scripts written for a single job, intermediate reports, screenshots and snapshots in .work/<task>/. Put regenerable exports under vN/build/ and raw measurements under vN/testing/raw/. Preserve source data independently.
- KiCad is the source of truth for schematics, board views, part assignments and quantities. Keep regenerable PDFs, BOMs and other plots out of docs/. Use vN/build/<board>/ for exports. Preserve original engineering notes, supplier-only data and approved release records.
- Move reviewed documentation, reusable test scripts and verified deliverables to their designated locations deliberately. Never treat a folder name as permission to delete files.
- Keep released sources and order packages immutable. Create a new revision for hardware changes. Keep board names stable. Use revision-local library tables and models.
- Check libraries, manufacturing settings, schematic ERC, PCB DRC and changed geometry. Report all unresolved findings and assumptions.
- Stage only explicit intended paths when asked to commit. Inspect the staged diff. Preserve unrelated changes and never force-add generated work.
