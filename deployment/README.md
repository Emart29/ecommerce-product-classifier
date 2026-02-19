# Deployment Instructions

## Deploying on Render

### API Service
1. Create a new **Web Service** on Render.
2. Connect your repository.
3. Select **Docker** as the Runtime.
4. Set the following Build Command (if necessary):
   - Render handles Dockerfiles automatically.
5. Set the following Environment Variables:
   - `MODEL_VERSION`: 1.0.0
   - `PYTHONUNBUFFERED`: 1
6. Port should be `8000`.

### Frontend Service
Render can host the frontend separately or as part of the Docker image.
If hosting separately:
1. Create a new **Static Site**.
2. Build Command: `npm run build`
3. Publish Directory: `dist`
4. Set `VITE_API_URL` to your API service URL.

## Local Deployment (Docker)
```bash
docker-compose up --build
```

## Production Verification Checklist
- [ ] Model loaded and `/health` returns 200.
- [ ] `/predict` responds with correct category.
- [ ] `predictions.db` is being populated.
- [ ] Drift reports are accessible via `/monitoring/drift/report`.
- [ ] Frontend dashboard displays charts correctly.
