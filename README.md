# SkillAura — Backend

A Flask REST API for the SkillAura learning dashboard. It manages user accounts, learning content, progress, quizzes, gamification, analytics and administrator operations using MongoDB.

[Frontend](https://github.com/Baluuuuu06/SkillAura-Frontend) · [Combined project](https://github.com/Baluuuuu06/LearningPathDashboard)

## Capabilities

- Email/password registration, login, profile updates, Google authentication and JWT access-token refresh.
- Skill roadmaps, module progress, project recommendations and topic-based quizzes.
- XP, levels, streaks, achievements and leaderboards.
- Dashboard statistics, notifications and administrator content management.
- AI learning-assistant endpoint using Google Gemini when configured.

## Technology stack

Python 3.11 · Flask 3.1 · PyMongo / MongoDB · Flask-JWT-Extended · Flask-Bcrypt · Flask-CORS · Flask-Limiter · Loguru · Google Gemini · Gunicorn

## Architecture

```mermaid
flowchart LR
  A["React frontend"] --> B["Flask REST blueprints"]
  B --> C["Controllers and authentication"]
  C --> D["Services and repositories"]
  D --> E[("MongoDB: lpd_db")]
  D --> F["Gemini assistant"]
```

## Structure

```text
SkillAura-Backend/
├── app.py            # Flask entry point and blueprint registration
├── config.py         # Environment configuration
├── controllers/      # Request handlers
├── middleware/       # Security and error handling
├── repositories/     # User data access
├── routes/           # REST endpoints
├── scripts/          # Database setup, seeders and local admin tools
├── services/         # Business logic and gamification
├── utils/            # MongoDB, Flask extensions and response utilities
├── seed.py
├── requirements.txt
└── runtime.txt
```

## Local development

Prerequisites: Python 3.11, pip and a local/disposable MongoDB database. Obtain your own Gemini credentials for the AI mentor.

```bash
git clone https://github.com/Baluuuuu06/SkillAura-Backend.git
cd SkillAura-Backend
python -m venv .venv
```

Activate the environment:

| Windows (PowerShell) | macOS / Linux |
| --- | --- |
| `.\.venv\Scripts\Activate.ps1` | `source .venv/bin/activate` |

```bash
python -m pip install -r requirements.txt
```

Create a `.env` file in the backend root using local values:

```env
MONGO_URI=mongodb://localhost:27017/lpd_db
JWT_SECRET_KEY=replace_with_a_strong_random_secret
GEMINI_API_KEY=your_own_key
GOOGLE_CLIENT_ID=your_public_google_oauth_client_id
PORT=5000
```

The application selects the `lpd_db` database in `utils/db.py`. Use a dedicated development MongoDB instance; do not run seed scripts on a production database. Never commit your `.env` or real credentials. A Gemini API key is needed for the current chatbot client initialization; do not use test placeholders in production.

For an **empty, disposable development database**, inspect the seed/setup scripts before using them:

```bash
python scripts/init_db.py
python seed.py
python scripts/seed_questions.py
```

The local administrator provisioning example is `scripts/create_admin.py`. Review and change its demonstration credential values locally before executing it; do not expose or reuse them.

Start Flask:

```bash
python app.py
```

The base URL is `http://127.0.0.1:5000/api/v1`. The read-only root `GET /` returns an API status message.

## API overview

| Endpoint group | Examples |
| --- | --- |
| `/api/v1/auth` | `POST /register`, `POST /login`, `POST /google-login`, `POST /refresh`, `PUT /profile` |
| `/api/v1` | `GET /skills`, `GET /roadmap/<skill_name>`, `GET /quiz/<skill_name>`, `POST /quiz/submit` |
| `/api/v1` | `GET /dashboard`, `GET /analytics`, `GET /leaderboard`, `GET /achievements` |
| `/api/v1/admin` | Users, roles, skills, projects and announcements |
| `/api/v1/notifications` | Notifications and read status |
| `/api/v1/chatbot/ask` | AI learning assistant |

Protected endpoints expect `Authorization: Bearer <access_token>`. The refresh endpoint expects a refresh token and returns a new access token.

## Testing and deployment

- Verify authentication/authorization, quiz grading, progress and duplicate submissions against a dedicated disposable or staging MongoDB.
- The code-hardening proposal [PR #1](https://github.com/Baluuuuu06/SkillAura-Backend/pull/1) passed isolated Flask endpoint smoke checks with simulated MongoDB, but real-database integration was blocked in the test environment. The proposal remains unmerged.
- Existing `test_*.py` and `scripts/test_*.py` files include manual integration probes; inspect their endpoints and writes before running them. Do not point them at production.
- For hosting, configure production environment variables and use the WSGI entry point `app:app` (for example with Gunicorn). Review CORS, JWT configuration, rate-limit storage and administrator provisioning before public deployment.

## Maintainer

[Bala Subrahmanyam Pasumarty](https://github.com/Baluuuuu06) · [Portfolio](https://my-portfolio-cdxs.vercel.app/)
