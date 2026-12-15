# MyRadAI v0.9 on Streamlit Community Cloud

This Streamlit wrapper runs the bundled HTML and JavaScript demo inside a scrolling frame. The assistant uses curated answers. The dose and RPP data are synthetic. No AI endpoint, database or Power BI credentials are required. An optional embedded report requires its own authorisation.

## Deploy

1. Extract the ZIP and upload all five files including .gitignore into the root of a new GitHub repository. Keep the exact filenames. Commit to main.
2. Sign in at https://share.streamlit.io and connect GitHub. Select Create app and deploy from GitHub.
3. Choose your repository, branch main and file streamlit_app.py. Under Advanced settings select Python 3.12. Leave secrets empty.
4. Click Deploy. Check access settings before sharing the assigned URL.
5. Open RPP dashboard / Power BI, select W005 and export six dose records. Try D6 in the assistant. Scroll within the app if the controls are below the visible area.

Use only demonstration data. Do not publish confidential records, internal reports, tokens or personal information. Local document searches last for the current page session. Changes to the demo are not saved. If a report cannot authenticate in an iframe, use the authorised open-report link.

## Local test

Use Python 3.12 in a virtual environment. From the extracted folder run

    python -m pip install -r requirements.txt
    python -m streamlit run streamlit_app.py

If deployment fails, check Cloud logs, the Python version and the case-sensitive HTML filename. If files are in a subfolder, point Cloud to the actual path of streamlit_app.py and keep the other files alongside it.

Deployment guide https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy
