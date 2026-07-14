# 📋 Job Hunting Tracker

A web application for managing job applications during my job hunting process in Japan —
tracking company names, positions, deadlines, and interview stages in one place.

## Why I Built This
While applying to multiple IT companies in Japan, tracking application status and deadlines
with a spreadsheet became difficult to manage. I built this web app to organize the process
more efficiently and to practice full-stack development with Flask.

## Tech Stack
- **Backend**: Python, Flask
- **Database**: SQLite
- **Frontend**: HTML, Jinja2, CSS

## Features
- Add job applications (company, position, applied date, deadline, status, memo)
- View all applications in a list
- (In progress) Edit and delete existing applications

## How to Run
\`\`\`bash
git clone https://github.com/oun-lun/job-hunting-tracker.git
cd job-hunting-tracker
pip install -r requirements.txt
python App.py
\`\`\`
Then open `http://127.0.0.1:5000` in your browser.

## What I Learned
- How Flask routing works and how GET/POST requests are handled
- Rendering dynamic HTML with the Jinja2 template engine
- Designing a simple CRUD database structure with SQLite

## Next Steps
- Add filtering by application status
- Deploy to a live server (Render)
- Refactor templates using template inheritance
