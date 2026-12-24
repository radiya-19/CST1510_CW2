# CST1510 Data App - COVID 19 App


# Overview
The COVID-19 Data Analysis App is a multipage web application developed using Streamlit. It provides country-wise COVID-19 information, including reported cases, deaths and population. Users can register and log in, explore and manage records, view interactive dashboards and visualisations, and use the AI feature to ask questions about the dataset.

# Data
The dataset is collected using the disease.sh COVID-19 API.

# Run It
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
streamlit run main.py       # start the app
# 
# What is in it 
- **Main Page** – Allows new users to create an account and existing users to log in using their username and password.
- **Data Page** – Displays the COVID-19 dataset, including the available records.
- **Dashboard** – Shows different charts, visualisations and key statistics to help understand the data.
- **Manage** – Allows users to add new records, delete existing ones or make changes to the data.
- **Ask AI** – Provides an AI chat feature where users can ask questions about the COVID-19 dataset and get answers based on the data.


# Folder Structure
```
CST1510_CW2/
  app_model/ai.py             (new)
  pages/4_Ask_AI.py           (new)
  requirements.txt            (new)
  README.md                   (new)
  tests/test_project.py       (new, optional)
  .streamlit/secrets.toml     (private, never uploaded)
```

---

## Main Features
1. User registration and login.
2. Viewing and searching COVID-19 records.
3. Interactive dashboards and visualisations.
4. Adding, updating and deleting records.
5. AI-powered questions and answers about the dataset.


## Technologies Used
Python, Streamlit, Pandas, SQLite, SQL, Bcrypt and Groq/OpenAI API.

Everything is in `LAB/W12_Lab.ipynb`.

| Part | |
|---|---|
| Step 1  | Get an API key and keep it safe |
| Step 2 | Your first AI call |
| Step 3 | Build `app_model/ai.py` |
| Step 4 | The chat page |
| Step 5 | README, final walk-through, commit |

## 