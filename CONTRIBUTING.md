# Contributing

These are community hardware guides for the firmwares/targets
[Cyber Controller](https://github.com/LxveAce/cyber-controller) supports. PRs welcome.

## How it's organized
- `data/projects.json` supplies the index with each project’s slug, name, group, chips, backend and upstream repository.
- `guides/<slug>.md` holds the source for each project guide. Firmware/OS guides follow
  the existing 9-section structure: Overview · Legal & Safety · Hardware & Purchasing · Building/Assembly ·
  Flashing & First Run · Integrate into Cyber Controller · Usage · Troubleshooting · Sources. Meta /
  defensive guides (e.g. `jammer-detection.md`) are conceptual rather than a single-device build, so they
  may use a topic-specific layout. Keep numbered sections that open with an Overview and close with Sources.
- Rebuild `pdf/<slug>.pdf` from its guide with `tools/build_pdfs.py`. Do not edit the PDF by hand.
- Rebuild `README.md` with `tools/build_readme.py` after editing the guides and data.

## Editing rules (accuracy first)
- **Cite your sources** in section 9. Pull chips/boards/offsets from the Cyber Controller profile and
  firmware facts from the upstream repo.
- **Never invent purchase links.** Name the vendor + an exact search string. Mark anything unverified
  as `verify: <what to check>` rather than asserting it.
- **Lawful framing.** Carry each project's danger labels (e.g. BlueJammer = lab-only/illegal-to-operate).
  Offensive RF (deauth/jam) is for authorized testing only.

## Regenerate after edits
```
python tools/build_readme.py     # rebuild the index from data/ + guides/
python tools/build_pdfs.py       # rebuild all PDFs (needs: pip install markdown xhtml2pdf)
```
