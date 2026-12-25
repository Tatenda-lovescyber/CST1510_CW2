# CST1510_CW2 (IT_project)

# GitEditor

A website that shows the different GitHub repositories within and organization, organizes it as a table, allows a logged in user to make changes to any of the information within the table and ask AI questions about it.
For Logistics&co, the IT organization.

**Data:**  GitHub repositories from the IT organization API, `https://api.github.com/orgs/python/repos` 

## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
streamlit run main.py       # start the app
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your key in it (never upload that file).

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | gets the data from the API |
| `load_data.py` | copies it into the database |
| `main.py`, `pages/` | the Streamlit app |
| `app_model/` | the code: database, users, data, login state, AI 