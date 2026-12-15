# smexy-barista

How much finer or coarser to grind for a new espresso dose, ratio or time, from one test shot. Darcy flow through the puck, solved with [sexyefdy](https://github.com/anojewel/sexyefdy).

- `app.py`: the Streamlit app.
- `study/main_derivation.ipynb`: the derivation, with checks of the solver against the formula.
- `src/models.py`: basket, puck, shot and recipe, on top of sexyefdy.

## Setup

```sh
git clone https://github.com/anojewel/smexy-barista.git
cd smexy-barista
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

`requirements.txt` installs the solver, [sexyefdy](https://github.com/anojewel/sexyefdy), from GitHub. To work on sexyefdy at the same time, clone it and install your copy over it with `pip install -e path/to/sexyefdy`.
