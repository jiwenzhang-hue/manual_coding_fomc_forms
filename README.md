# FOMC manual coding app

## App layout and local setup

Edit each statement form in its own folder. Streamlit uses three short launchers at the repository root. `app.py` opens inflation minutes, `inflationstatementapp.py` opens inflation statements, and `laborstatementapp.py` opens labor statements.

| Form | Questions and interface | Save responses and export Excel |
| --- | --- | --- |
| Inflation statements | [app.py](forms/inflation_statements/app.py) | [storage.py](forms/inflation_statements/storage.py) |
| Labor statements | [app.py](forms/labor_statements/app.py) | [storage.py](forms/labor_statements/storage.py) |

From the repository root, create a Python 3.11 environment and install the dependencies.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Run one form at a time from the repository root.

| Form | Command |
| --- | --- |
| Inflation statements | `python -m streamlit run inflationstatementapp.py` |
| Inflation minutes | `python -m streamlit run inflation/minutes.app/app.py` |
| Labor statements | `python -m streamlit run laborstatementapp.py` |

Setup files live in [setup/](setup/). Copy [the Supabase secrets template](setup/secrets.example.toml) to `.streamlit/secrets.toml` for local use. Enter production values in Streamlit Cloud Secrets. The [database setup script](setup/setup_database.sql) creates `fomc_responses` for a fresh database. Review the owner UUID in its policy before running it.

Open the local URL, select **Start coding** after entering your name and email, and submit each completed record. Save the progress file before pausing. Upload it under **Resume saved progress** in the same form to continue.

Historical Google Sheets setup files are in [docs/archive/](docs/archive/).
