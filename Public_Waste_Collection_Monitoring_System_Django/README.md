

## 5. Deploy on Render (demo deployment)
Push the project to GitHub, then create a Render **Web Service** connected to the repository.
- Runtime: Python 3
- Root Directory: leave blank
- Build Command: `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
- Start Command: `gunicorn waste_monitor.wsgi:application`
- Instance: Free (for a student demo)

Add environment variables:
- `SECRET_KEY`: generate a long random secret value
- `DEBUG`: `False`

After deployment, create a staff account from the Render Shell:
`python manage.py createsuperuser`

Important: Render Free web services have an ephemeral filesystem. This starter uses SQLite and local media uploads, so complaint records and uploaded photos can be lost when the service restarts, sleeps, or redeploys. Use a persistent database and suitable media storage for a real pilot. Render's free PostgreSQL offering currently expires after 30 days. Free web services also sleep after 15 minutes without traffic. This setup is for a classroom demonstration, not a permanent municipal service.
