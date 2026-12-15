# smexy-barista

How much finer or coarser to grind for a new espresso dose, ratio or time, from one test shot. Darcy flow through the puck, solved with [sexyefdy](https://github.com/anojewel/sexyefdy).

- `app.py`: the Streamlit app.
- `study/main_derivation.ipynb`: the derivation, with checks of the solver against the formula.
- `src/models.py`: basket, puck, shot and recipe, on top of sexyefdy.

## Setup

`src/models.py` imports sexyefdy from the folder next to this repo, so clone both side by side:

```sh
git clone https://github.com/anojewel/sexyefdy.git
git clone https://github.com/anojewel/smexy-barista.git
cd smexy-barista
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
