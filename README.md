# Discount Discovery

The existing storefront is still available as `index3.html`. A Django version
of the same page is served at `/`, with product search backed by the catalog
database.

## Run locally on Windows

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/` for the storefront or
`http://127.0.0.1:8000/admin/` to manage products. Add active products in the
admin to use the search box. Product image paths should be filenames from the
existing `images/` folder, such as `Screenshot_4.png`.

The development secret key is only a local fallback. Set `DJANGO_SECRET_KEY`
to a private value and configure `DJANGO_DEBUG` and `DJANGO_ALLOWED_HOSTS`
before deploying.
