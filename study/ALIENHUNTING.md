# Alien Hunting

A 👾 means "not checked yet". A cell loses its 👾 only once you could defend it in the report without looking.

## Rules

1. **Follow the Order below, one cell at a time.** It goes from the main result out to the details, and each step only needs the ones before it.
2. **Say it back.** Explain the cell in your own words, out loud or in chat. If you can't, it isn't cleared.
3. **Math cells.** Each line follows from the one above it. Every symbol has been defined already. You know why every assumption holds, or which Limit it belongs to.
4. **Mapping cells** ("This is computed in …"). Run them and match the code to the math line by line: same variables, same signs, same boundary values.
5. **Check and code cells.** Run them and know what result to expect *before* you look, and why.
6. **Found something wrong or unclear?** Keep the 👾 and ask Claude to fix it. Clear it only after you've re-checked the fixed version.
7. **Claude deletes the marker** once you pass.
   - Markdown: the `👾` line and the blank line under it go.
   - Code: the `# 👾 end name` line goes, and `# 👾 name:` becomes a plain `#` comment.
8. **One question at a time.**

## Order

Each alien has a code: the section letter and its place in that section. The code sits on the 👾 line (`👾 D3`) or in the code marker (`# 👾 D8 check: ...`).

Q The Question · D Darcy's Law · S Shape of k · G Grind Size to k · C Calibration · R Dose to Grind · L Limits · E Implementation Example · U How to Use

Easy wins first, then the headline result, then what backs it up.

1. **Warm-up:** W1, W2 (imports, units), Q1
2. **Darcy:** D1, D2, D3, G1, R1, R2, R3, S1, S2, S3, D3
3. **Grain size:** G1
4. **The answer:** R1, R2, R3, S1, S2, S3, R3 (this is the whole result; everything after it is support)
5. **Calibration:** C1, C2
6. **Limits:** L1
7. **The solver:** D4, D5, D6, D7, D8, C3, R4
8. **Shape, the easy part:** S1, S2, S3, S6, S7, S8, S9
9. **Shape, the hard part:** S3, S4, S5 (compaction, and the result doesn't need it)
10. **Sauter mean:** G2, G3
11. **Using it:** E1 to E9, U1

## When stuck: /learn

Paste the cell, or name it by what it says (not by cell number), and say what you want:

- `/learn explain the cell that integrates Darcy from the outlet to the pump. I don't get why u < 0`
- `/learn give me a physical picture of why a zoomed bed gives k = C d^2`
- `/learn quiz me on the Shape of k section, one question at a time`
- `/learn what would break in the dose-to-grind result if the bed packed tighter at higher doses?`

Ask for a quiz after each section. If you pass it, the section's aliens are cleared.

## Tracker

One alien = one markdown cell or one code group (its start and end markers count once). W1 and W2 were cleared before the codes existed.

| Originally | Eliminated | Remaining |
|---|---|---|
| 41 | 13 | 28 |

Eliminated so far: W1 (imports), W2 (units), Q1, D1, D2, D3, G1, R1, R2, R3, S1, S2, S3

Claude updates this after every elimination.
