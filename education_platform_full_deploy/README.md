# Education Platform — Full Deployable App

This repository contains a static frontend (in `public/`) and a Node/Express backend that serves the frontend and provides a small SQLite database for projects.

## Run locally (quick)
1. Install Node.js (v16+).
2. In project root:
   ```bash
   npm install
   npm start
   ```
3. Open http://localhost:3000

## Run with Docker
```bash
docker build -t education-platform .
docker run -p 3000:3000 -v $(pwd)/data:/app/data education-platform
```

## Deploy options
- **Heroku**: `heroku create && git push heroku main` (make sure Procfile exists).
- **Render / Railway**: Create a new web service, connect your GitHub repo, set the build command `npm ci` and start `npm start`.
- **Docker on any host**: build and run as above.

## Notes
- Data persisted in `data/app.db` (SQLite). If using ephemeral hosting, mount a persistent volume or use a managed DB for production.
- API endpoints:
  - `GET /api/projects` — list projects (supports `?q=search`).
  - `GET /api/projects/:id` — get project.
  - `POST /api/projects` — create project (JSON body: `title`, `description`, `department`, `tags`).
  - `DELETE /api/projects/:id` — delete project.
