# AI-Powered CRM Lead Intelligence & Automation Hub

A beginner-friendly portfolio prototype built with Python, Streamlit and Pandas.

## What it does
- Adds leads through a form or imports a CSV.
- Scores leads using transparent qualification rules.
- Classifies leads as Hot, Warm or Cold.
- Recommends next steps for sales follow-up.
- Generates a personalized follow-up email draft.
- Exports scored leads to CSV.

> Important: The current version is a working rule-based prototype. It does not yet call an external generative AI model. Describe it accurately as an AI-ready CRM automation prototype until you integrate and test an AI API.

## Run locally

1. Install Python 3.10 or newer.
2. Extract this project folder.
3. Open a terminal in the project folder.
4. Run:

```bash
python -m venv .venv
```

Activate the environment:

**Windows**
```bash
.venv\Scripts\activate
```

**macOS/Linux**
```bash
source .venv/bin/activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Start the app:

```bash
streamlit run app.py
```

The app will open in your browser.

## CSV format

Use these exact column names:

`Name, Company, Email, Source, Budget, Interest, Message`

A sample dataset is included as `sample_leads.csv`.

## Publish it on GitHub

1. Create a GitHub account at https://github.com/
2. Create a new public repository named `ai-crm-lead-intelligence-hub`.
3. Upload `app.py`, `requirements.txt`, `README.md`, and `sample_leads.csv`.
4. Add screenshots of the running application to a `screenshots` folder.
5. In the repository, open **Settings → General** and add a short description.

## Deploy a live demo with Streamlit Community Cloud

1. Push the repository to GitHub.
2. Visit https://share.streamlit.io/
3. Sign in with GitHub and authorize access.
4. Select your repository, branch `main`, and main file `app.py`.
5. Click Deploy.
6. Test the public URL before adding it to LinkedIn.

## Suggested LinkedIn project description

Built a CRM lead intelligence prototype using Python and Streamlit to capture and organize prospects, apply explainable lead scoring, categorize leads, recommend follow-up actions, and generate personalized email drafts. Exploring integrations with generative AI APIs, REST APIs, and workflow automation tools.

## Next development milestones
- Add Gemini/OpenAI API integration for enquiry summarization and contextual email generation.
- Add CRM REST API integration (start with a sandbox or mock API).
- Add n8n automation for human-approved follow-up tasks.
- Add a database and authentication before using real customer information.

## Responsible use
Use synthetic or anonymized data. Do not upload real customer personal data to a public demo.
