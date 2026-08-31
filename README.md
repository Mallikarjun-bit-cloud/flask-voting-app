# Flask Voting Application & Git Workflow

A lightweight Flask web application providing simple in-memory candidate voting and health checking endpoints, developed using professional Git branching and software versioning workflows.

## Installation & Setup Steps

1. Clone the repository:
   ```bash
   git clone [https://github.com/Mallikarjun-bit-cloud/flask-voting-app.git](https://github.com/mallikarjun-bit-cloud/flask-voting-app.git)
   cd flask-voting-app
Create and activate a virtual environment:
Powershell: Admin : cd to project-folder>python -m venv venv
source venv/bin/activate  # On Windows: .\venv\Scripts\activate
Install dependencies:in same directory: pip install flask
Run the application:using same directory : python app.py
Access the app at http://localhost:5000.API Endpoint ReferenceEndpointMethodDescriptionExample Response/GETReturns welcome text"Welcome to the App"/healthGETChecks app operational status"App is running"/vote/<name>GETRecords one vote for candidate <name>{"current_votes": 1, "message": "Vote recorded for Alice"}/resultsGETReturns all candidate vote counts in JSON{"alice": 2, "bob": 1}/resetGETClears all vote counts from memory{"message": "All votes have been reset successfully"}Git WorkflowDevelopment strictly followed a feature-branching model:dev Branch: All endpoint development, testing, and enhancements were built here.main Branch: Serves strictly as the production branch. dev was merged into main only after complete verification.Version HistoryVersionFeatures Includedv1.0Initial server setup with / and /health base endpoints.v2.0Voting system implementation (/vote/<name>, /results) and clear database action (/reset).
Screenshots Application Running in Browser GitHub Branches (dev & main)Git Commit & Merge History
<img width="1366" height="768" alt="image" src="https://github.com/user-attachments/assets/9a09c07d-fdf7-488b-87cd-eb0e87a9c580" />
Version 2.0 Release Screenshot
<img width="1366" height="768" alt="image" src="https://github.com/user-attachments/assets/edd44a18-dae0-41eb-a434-0f0eecabe8ff" />

Push your completed README to GitHub[cite: 2]:
```bash
git checkout dev
git add README.md
git commit -m "docs: Add comprehensive README with API details and Git workflow"
git push origin dev
git checkout main
git merge dev
git push origin main
