# Contributing a guide

Start with the task you tried. Name the page and copy the label of the control you used. Tell the reader what to expect and where to stop if the result differs. A missing **Flash** button may be the whole answer.

## Check the claim

Compare the profile in [Cyber Controller](https://github.com/LxveAce/cyber-controller/tree/dev/src/config/profiles) with the matching workspace row. Check the template and its click handler. A backend can exist without a button. If the profile names a board that the release doesn't cover, explain the gap.

Cite the project and its author. Keep license notices and any danger labels. Check the exact version before claiming a working device or a download. See [what support means](docs/support-levels.md).

Use only equipment and networks you're authorized to test. Don't include passwords, private captures or device identifiers. Keep jammer entries to study and warnings. See [acceptable use](DISCLAIMER.md).

Only include a screenshot you checked against the current screen. The older connection drawings in `assets/` are separate illustrations. They don't establish a current install path or pinout.

## Update the files

1. Write `guides/<slug>.md`. Give it a title and a source link. For a firmware guide, link to its JSON file under `src/config/profiles/`. Choose headings that fit the task.
2. Add a matching entry to `data/projects.json` if needed. Use the same slug for the guide and PDF. The `backend` field records the profile setting. Use `workspace` for the route or limit readers see in the index.
3. Run the [coverage check](COVERAGE.md) if the profile list or guide set changed. Update the counts and missing profiles there.

## Build a reading copy

With Python 3.12 and the packages in `tools/requirements.txt` plus pytest installed, run these commands from this checkout. Replace `arch-usb` with your slug. Omit the slug to rebuild all PDFs.

```sh
python tools/build_pdfs.py arch-usb
python tools/build_readme.py
python -m pytest -q
```

Check the printed engine name. Use xhtml2pdf for the committed copies. Open the PDF and check the last paragraph and source links. The tests check file presence, references and index contents. They don't compare the PDF text to the guide.

Include the guide and its PDF together. Don't edit the generated index by hand.
