# Dockerized Math API

A containerized full-stack math application built using FastAPI, PostgreSQL, Node.js, and Docker Compose.

## Features

- Perform mathematical calculations through API requests
- Store calculation history in PostgreSQL
- Multi-container architecture using Docker Compose
- Backend built with FastAPI
- Frontend built with Node.js and HTML

## Tech Stack

- FastAPI
- PostgreSQL
- Node.js
- Docker Compose
- Python

## Project Structure

```bash
dockerized-math-api/
├── backend/
├── frontend/
├── docker-compose.yml
├── .gitignore
├── README.md
```

## Setup Instructions

### Clone Repository

```bash
git clone <your-repo-url>
cd dockerized-math-api
```

### Run Application

```bash
docker-compose up --build
```

## Services

Frontend:
```bash
http://localhost:3000
```

Backend:
```bash
http://localhost:8000
```

## Future Improvements

- JWT Authentication
- ORM Integration
- API Documentation
- Deployment on Cloud
- Unit Testing