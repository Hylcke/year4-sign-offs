# Changes

Every change to the app is listed here, newest first. The same list appears in the app under **More**, then **See changes**. When you change the app, add an entry here and to `CHANGES` near the top of the script in `index.html`, then raise `APP_VERSION` and the cache name in `sw.js`.

## 1.2, 7 December 2026

**Corrects the procedure groups.** Version 1.1 was built from a copy of the official list whose table columns had run together, and six procedures ended up in the wrong group. The groups below are checked against the table in "List of Mandatory Procedures that need to be signed off by end of Year 5 - Logbook", starting with Year 4 (2026-27).

| Group | Procedures | Sign offs |
|---|---|---|
| **Mandatory Priority**, 4 attempts + 1 competency | ECG, IM injection, SC injection, IV cannulation, phlebotomy (blood collection needle), blood cultures, winged phlebotomy, nebulisers, oxygen therapy, urinary catheterisation | 10 × 5 = 50 |
| **Mandatory Required**, 2 attempts | ABGs, blood glucose, IV bolus, medication preparation, surgical scrubbing, urinalysis, VBGs, wound closure, wound swab | 9 × 2 = 18 |
| **Others**, on the GMC list, no set number, not counted | Intradermal injection, IV infusion (gravity), local anaesthetic, NG tube, urine pregnancy test, peak flow | 0 |
| **Total** | 34 in Year 4, 34 in Year 5 | **68** |

What moved compared with 1.1:

| Procedure | 1.1 | 1.2 |
|---|---|---|
| Intradermal injection | Priority | Others |
| Wound closure | Priority | Required |
| Nebulisers | Others | Priority |
| Oxygen therapy | Required | Priority |
| IV infusion (gravity) | Required | Others |
| Wound swab | Others | Required |

**Your data.** No dates are lost, whether you update from 1.0 or 1.1, or restore a backup from either.

- A procedure that stays in the same group keeps every box exactly where it was.
- A procedure that moves group fills its attempt boxes with the earliest dates. The competency box is never filled automatically, because it needs its own assessment.
- If a procedure now has fewer boxes than the dates you logged (for example wound closure going from 5 boxes to 2), the extra dates are listed on its card as "Also logged". They are saved, backed up and restored with everything else.
- On the first load after the update, the app keeps an untouched copy of your old data in the browser under `y4signoffs.v1.before-1.2`, and the What's new note says how many dates were kept.
- Saved data and backups are now format 5. Backups record `"v": 5`, `"appVersion": "1.2"`, and the listed extra dates under `"x"`.

## 1.1, 7 December 2026

- Added the Others section for procedures with no set number, and the running total out of 68 on the Procedures tab, with 34 as the aim for Year 4.
- More shows the version number and a See changes button. People updating see a one-off note.
- The printable booklet and A4 sheet gained the Others group. Their HTML sources are in `print/src/`.
- **Mistake:** six procedures were in the wrong group (see 1.2). Do not use the 1.1 print files.

## 1.0, 6 October 2026

First release: procedures, block requirements for all seven sections, Next tab, backup and restore to a file, offline use, and printable logs.
