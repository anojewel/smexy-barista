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

The notebook is `study/main_derivation.ipynb`. Each alien has a code: the section letter and its place in that section. The code sits on the 👾 line (`👾 D3`) or in the code marker (`# 👾 V1 check: ...`).

Q The Question · D Darcy in a Uniform Puck · V Checks · K From Grind to k · H The Answer by Hand · C What the Code Does · S The Shape of k · L Limits · A Answer

Easy wins first, then the headline result, then what backs it up.

1. **Warm-up:** Q1, Q2 (imports), Q3 (units)
2. **Darcy:** D1, D2, D3
3. **Grain size:** K1
4. **The answer:** H1, H2, H3, H4 (this is the whole result; everything after it is support)
5. **The solver:** D4, V1
6. **The code:** C1, C2, V2
7. **The app, rebuilt:** V3, V4, V5
8. **Shape, the easy part:** S2, S3, S8, V6
9. **Shape, the hard part:** S5, S6 (compaction, and the result doesn't need it)
10. **Shape that breaks it:** S7, V7
11. **Wrap-up:** L1, A1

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
| 29 | 0 | 29 |

Eliminated so far: none in this notebook. Two cells came over already cleared from the old one and carry no 👾: the Shape of k intro ($s$ and $k_0\hat k$) and the compaction setup.

Claude updates this after every elimination.
