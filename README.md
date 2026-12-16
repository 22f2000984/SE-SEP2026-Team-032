# Mentor Connect: Student Mentoring and Career Support Platform

IIT Madras BS, Software Engineering project, September 2026 term. Team 032 (Himalayan Coders).

Students describe the guidance they need, mentors describe what they offer, and the programme admin (IIC team)
matches them. Weekly check-ins then show the admin which mentorships need help.
Students and mentors cannot browse each other.

| | Address |
|---|---|
| Live website | https://se-sep2026-team-032-frontend.vercel.app |
| Live API | https://mentor-connect-api-owhe.onrender.com |
| API documentation | https://mentor-connect-api-owhe.onrender.com/api/docs |

The free server sleeps when unused, so the first request can take up to a minute.

## Where the code is

| Folder | What it holds |
|---|---|
| `Milestone 3/backend/` | The backend: Python, Flask, the database models, the API and its pytest tests |
| `Milestone 2/frontend/` | The website: Vue 3 and Vite, with its Vitest tests |
| `Milestone 3/DEPLOY.md` | How to host it (Render, Supabase, Vercel) and every setting |
| `.github/workflows/` | The daily reminder job and the keep-awake job |

The folder names show the milestone in which each part was started. Both hold the final code.

## What you need

- Python 3.9 or newer
- Node.js 18 or newer
- No accounts or keys are needed to run it on your own computer

## Run it on your computer

Open two terminals in the project folder.

**Terminal 1: the backend** (http://localhost:5001)

```bash
cd "Milestone 3/backend"
python3 -m venv venv
source venv/bin/activate            # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                # Windows: copy .env.example .env
python app.py
```

The copied `.env` turns on sample people (`LOAD_DEMO_DATA=1`). The data is kept in a local SQLite file.

**Terminal 2: the website** (http://localhost:5173)

```bash
cd "Milestone 2/frontend"
npm install
cp .env.example .env.local          # Windows: copy .env.example .env.local
npm run dev
```

`.env.local` tells the website where the backend is. Without it the website runs alone on sample data in the browser.

## Log in

The password of every sample account is `demo123`.

| Role | Email |
|---|---|
| Admin | `admin@client.test` |
| Student | `asha@ds.study.iitm.ac.in` |
| Mentor | `meera@mentor.test` |

New students must register with an IITM email. Mentors can use any email, fill in their profile, and wait for the admin to verify it.

## A short walk through the app

1. Log in as the admin, open **Matches**, pick a waiting student and propose one of the recommended mentors.
2. Log in as that mentor and accept. Log in as the student and accept.
3. Log in as the admin and confirm the match. Weekly check-ins are now planned.
4. The student and mentor answer a check-in when it is due (from the second week). A low rating appears under **Pulse** for the admin.

## Run the tests

```bash
cd "Milestone 3/backend"
source venv/bin/activate
pytest -v                           # 160 tests, each with its own in-memory database
```

```bash
cd "Milestone 2/frontend"
npm test                            # 63 tests
```

No keys are needed. The tests never call OpenAI or send email.

## Optional services

Put these in `Milestone 3/backend/.env`. Each one may stay empty.

| Setting | Turns on | If empty |
|---|---|---|
| `OPENAI_API_KEY` | AI scoring in Smart Match and AI review of check-ins | Simple rules are used |
| `BREVO_API_KEY`, `EMAIL_FROM` | Real emails | Emails are only listed in the admin's email log |
| `DATABASE_URL` | Supabase Postgres | A local SQLite file |
| `JOBS_SECRET` | The reminder job | The job is off |

## Common problems

| You see | Do this |
|---|---|
| "Cannot reach the server" on the website | Start the backend, or wait a minute for the live server to wake |
| Port 5001 already in use | Stop the other program using it |
| No sample accounts | Set `LOAD_DEMO_DATA=1`, delete `Milestone 3/backend/instance/mentor_connect.db`, start again |

## More reading

- `Milestone 3/backend/README.md`: a reading guide to the code for Python beginners
- `Milestone 3/backend/swagger.yaml`: the API with the user story behind each call
