FROM python:latest
COPY . /srv
CMD ["python", "/srv/portal/main.py"]
