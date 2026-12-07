# Changes

Every change to the app is listed here, newest first. The same list appears in the app under **More**, then **See changes**. When you change the app, add an entry here and to `CHANGES` near the top of the script in `index.html`, then raise `APP_VERSION` and the cache name in `sw.js`.

## 1.1, 7 December 2026

**Procedures now match the official list.** The source is "List of Mandatory Procedures that need to be signed off by end of Year 5 - Logbook", starting with Year 4 (2026-27).

- **Priority, 10 procedures, 4 attempts + 1 competency = 5 each (50):** ECG, intradermal, intramuscular and subcutaneous injections, IV cannulation, phlebotomy with a blood collection needle, blood cultures, winged phlebotomy, wound closure, urinary catheterisation. Unchanged.
- **Required, 9 procedures, 2 attempts each (18):** ABGs, blood glucose, IV infusion (gravity), IV bolus, medication preparation, surgical scrubbing, urinalysis, VBGs, oxygen therapy.
- **Others, 6 procedures, no set number, not counted:** local anaesthetic, NG tube, urine pregnancy test, peak flow, nebulisers, wound swab. Version 1.0 wrongly listed these as Required with 2 attempts each, which made the total 80 instead of 68.
- **Total: 68 sign offs by the end of Year 5**, 34 in Year 4 and 34 in Year 5. The list does not say how the 34 split by procedure.

Other changes:

- The Procedures tab shows how many of the 68 you have, with 34 as the aim for Year 4.
- Others can be logged as many times as you like (up to 12 dates each). They never show as complete and never appear in Procedures to chase.
- More shows the version number and a See changes button.
- People updating from 1.0 see a one-off note saying the update kept their data.
- The printable booklet and A4 sheet have the new three groups. Their HTML sources are now in `print/src/`.

**Your data.** Nothing is lost. Every procedure keeps the same internal name, so dates carry over, including dates for the six procedures that moved. On first opening 1.1 the app stores an untouched copy of the 1.0 data in the browser under `y4signoffs.v1.before-1.1`, then upgrades the saved data to format 4. Backup files from 1.0 restore as normal. Backups made in 1.1 record `"v": 4` and `"appVersion": "1.1"`.

## 1.0, 6 October 2026

First release: procedures, block requirements for all seven sections, Next tab, backup and restore to a file, offline use, and printable logs.
