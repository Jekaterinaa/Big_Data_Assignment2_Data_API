# Students Data API — Docker Setup

This project is a **FastAPI** application that serves student data from `data.py`, with a simple CLI client (`client.py`) that calls the API endpoints.

## Project structure (relevant files)

- `main.py` — FastAPI app (API endpoints)
- `data.py` — `big_data_students` dataset
- `client.py` — CLI client making HTTP calls to the API
- `requirements.txt` — Python dependencies
- `Dockerfile` — Docker image build instructions

---

## Dockerfile

The Docker image is based on **Python 3.12** and runs the API using `uvicorn`.

```dockerfile
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY . /app

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Notes
- `PYTHONDONTWRITEBYTECODE=1` prevents creating `.pyc` files in the container.
- `PYTHONUNBUFFERED=1` makes logs appear immediately (useful for Docker logging).
- `EXPOSE 8000` matches the port used by uvicorn.

---

## Steps to create the Docker image

### 1) Confirm dependencies
`requirements.txt` must include at least:

- `fastapi`
- `uvicorn[standard]`
- `requests` (needed for `client.py` on the host machine)

Install locally if needed:
```bash
python3 -m pip install -r requirements.txt
```

### 2) Build the Docker image
Run this **from the project directory**:

```bash
docker build -t students-api:latest .
```

> If your Dockerfile is named `dockerfile` (lowercase) instead of `Dockerfile`, build with:
> ```bash
> docker build -f dockerfile -t students-api:latest .
> ```

### 3) Run a container from the image
```bash
docker run --rm -p 8000:8000 --name students-api students-api:latest
```

- `-p 8000:8000` publishes the container port to `localhost:8000`
- `--rm` removes the container when it stops

---

## Testing the container

### Option A: Test with curl
In a new terminal while the container is running:

```bash
curl -s http://127.0.0.1:8000/
curl -s http://127.0.0.1:8000/students
curl -s http://127.0.0.1:8000/students/names
curl -s http://127.0.0.1:8000/students/youngest
curl -s http://127.0.0.1:8000/students/oldest
curl -s http://127.0.0.1:8000/students/grade-10
```

### Option B: Test with `client.py`
With the Docker container running (API available on `http://127.0.0.1:8000`):

```bash
python3 client.py
```

---

## Useful commands

Stop the running container:
```bash
docker stop students-api
```

List images:
```bash
docker images | grep students-api
```

Remove the image:
```bash
docker rmi students-api:latest
```