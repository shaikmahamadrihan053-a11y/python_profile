# 20+ Years Experience — Professional Portfolio

A modern, responsive personal portfolio website with a prefilled 20+ years experience profile built with HTML, CSS, JavaScript,
Python Django, and SQLite. Most visible website text and content can be edited
from the Django Admin panel.

## Run on Windows using VS Code

1. Extract this ZIP file.
2. Open the extracted `professional_user_portfolio` folder in VS Code.
3. Open Terminal > New Terminal and run:

```bash
python -m venv venv
venv\\Scripts\\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

4. Visit the website: http://127.0.0.1:8000/
5. Visit the admin panel: http://127.0.0.1:8000/admin/

Log in with the superuser username and password created above.

## Edit website content in Admin

- **Site content**: name, role, tagline, hero heading, introduction, about text,
  experience, statistics, location, email, phone, social links, and footer.
- **Projects**: project title, category, description, image, project link, and order.
- **Skills**: skill name, group, proficiency label, and order.
- **Services**: service title and description.
- **Testimonials**: client name, role, and quote.

The database is SQLite (`db.sqlite3`) and is created after running migrations.
Uploaded project images are stored in `media/`.

## Deployment note

This is a local development starter. Before publishing online, use a secure
SECRET_KEY, set DEBUG=False, configure ALLOWED_HOSTS, HTTPS, and production
static/media hosting.
