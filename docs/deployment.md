# Deployment Guide

## Frontend on Vercel

1. Set root directory to `frontend`.
2. Set build command to `npm run build`.
3. Set output directory to `dist`.
4. Add `VITE_API_BASE=https://your-render-service.onrender.com/api`.

## Backend on Render

1. Create a Web Service from the repository.
2. Set root directory to `backend`.
3. Set start command to `uvicorn app.main:app --host 0.0.0.0 --port $PORT`.
4. Add environment variables from `backend/.env.example`.
5. Attach PostgreSQL and persistent disk storage for uploaded documents and vector data.

