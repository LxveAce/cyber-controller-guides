# Contributing a guide

Write down what you tried and where you tried it. Use the page name and the exact label on the control. Explain what the reader should see and when to stop. Sometimes the most useful thing you can tell someone is why there's no **Flash** button.

## Check the claim

Compare the profile in [Cyber Controller](https://github.com/LxveAce/cyber-controller/tree/dev/src/config/profiles) with the matching workspace row. Check the template and its click handler. A backend alone doesn't tell you whether the page has a button. If the profile names a board that the release doesn't cover, explain the gap.

Cite the project and its author. Check the license for the version you used and include the project in [Credits](CREDITS.md). Keep license notices and any danger labels. Check the exact version before claiming a working device or a download. See [what support means](docs/support-levels.md).

Use only equipment and networks you're authorized to test. Leave passwords, private captures and device identifiers out of the guide. Limit jammer entries to study and warnings. See [acceptable use](DISCLAIMER.md).

Check screenshots against the current app before you include them. The older drawings in `assets/` illustrate connections. Don't rely on them for current installation instructions or pinouts.

## Update the files

1. Write `guides/<slug>.md`. Give it a title and a source link. For a firmware guide, link to its JSON file under `src/config/profiles/`. Choose headings that fit the task.
2. Add a matching entry to `data/projects.json` if needed. Use the same slug for the guide and PDF. Copy the profile setting into `backend`. In `workspace`, tell readers where to find the feature or why it's unavailable. That text appears in the index.
3. Run the [coverage check](COVERAGE.md) if the profile list or guide set changed. Update the counts and missing profiles there.

## Build a reading copy

Use Python 3.12. Install pytest and the packages in `tools/requirements.txt`. Run these commands from the root of this checkout. Replace `arch-usb` with your slug, or leave it out to rebuild every PDF.

```sh
python tools/build_pdfs.py arch-usb
python tools/build_readme.py
python -m pytest -q
```

Check that the builder printed `xhtml2pdf` for each PDF you plan to commit. Open the file and check the last paragraph and the source links. The tests catch missing files, broken local links, missing profile links and an out-of-date index. They don't compare the text in the PDF with the guide.

Include the guide and its PDF together. Don't edit the generated index by hand.
