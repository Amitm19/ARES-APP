# FROM python:3.8-slim-buster

# ADD backend/requirements.txt /app/requirements.txt

# RUN pip install --upgrade pip
# RUN pip install -r /app/requirements.txt

# ADD backend /app

# WORKDIR /app

# ENTRYPOINT [ "python" ]

# CMD [ "app.py" ]
FROM python:3.11

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["python", "app.py"]