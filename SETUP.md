# 🛠️ Team Setup Guide

This guide helps team members quickly set up the development environment.

---

## ⚡ Quick Setup (5 minutes)

### Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop) (latest version)
- [Git](https://git-scm.com/)
- [VS Code](https://code.visualstudio.com/) (recommended)

### Step 1: Clone Repository

```bash
git clone git@github.com:sophatvitou/EcomBI.git
cd EcomBI/data-eng-project
```

### Step 2: Set Up Environment

```bash
# Copy environment template
cp .env.example .env

# Windows Command Prompt (if cp doesn't work)
copy .env.example .env
```

### Step 3: Start All Services

```bash
docker-compose up -d
```

### Step 4: Wait for Services to Be Healthy

```bash
docker-compose ps
```

Expected output:
```
NAME                    STATUS
postgres                Up (healthy)
pgadmin                 Up (healthy)
airflow-webserver       Up (healthy)
airflow-scheduler       Up (healthy)
airflow-worker          Up (healthy)
fastapi-api             Up (healthy)
```

### Step 5: Access Services

| Service | URL | Login |
|---------|-----|-------|
| **Airflow** | http://localhost:8080 | `airflow` / `airflow` |
| **Dashboard** | http://localhost:8501 | None |
| **pgAdmin** | http://localhost:5050 | `admin@dataeng.local` / `pgadmin123` |
| **API Docs** | http://localhost:8000/docs | None |

---

## 🔧 Troubleshooting

### Docker Services Won't Start

```bash
# Make sure Docker Desktop is running
# Then try rebuilding
docker-compose down -v
docker-compose up -d --build
```

### Port Already in Use

```bash
# Windows: Find and kill process on port 8080
netstat -ano | findstr :8080
taskkill /PID <PID> /F

# Mac/Linux:
lsof -i :8080
kill -9 <PID>
```

### Airflow Not Accessible

```bash
# Check logs
docker-compose logs airflow-webserver

# Wait longer (2-3 minutes) for initialization
# Then refresh browser
```

### Database Connection Failed

```bash
# Verify PostgreSQL is running
docker-compose ps postgres

# Check database initialization
docker-compose logs postgres
```

---

## 📖 Daily Development Commands

```bash
# Start work
docker-compose up -d

# View logs
docker-compose logs -f airflow-scheduler

# Stop work
docker-compose down

# Full reset (loses data)
docker-compose down -v

# Rebuild after code changes
docker-compose up -d --build
```

---

## 🎯 Common Tasks

### Running a DAG Manually

```bash
# Via Airflow UI (easiest)
# 1. Go to http://localhost:8080
# 2. Find ecommerce_ingest_pipeline
# 3. Click play button

# Via command line
docker exec airflow-scheduler airflow dags trigger ecommerce_ingest_pipeline
```

### Checking Database

```bash
# Connect to PostgreSQL
docker exec -it postgres psql -U admin -d ecommerce_db

# List tables
\dt raw.*

# View sample data
SELECT * FROM raw.users LIMIT 10;

# Exit
\q
```

### Running dbt

```bash
# Run all transformations
docker exec ecommerce_dbt dbt run

# Test data quality
docker exec ecommerce_dbt dbt test

# Generate documentation
docker exec ecommerce_dbt dbt docs generate
```

---

## 📝 Environment Variables

**Key variables in `.env`:**

| Variable | Purpose | Example |
|----------|---------|---------|
| `DB_HOST` | Database hostname | `postgres` |
| `DB_PORT` | Database port | `5432` |
| `DB_USER` | Database user | `admin` |
| `DB_PASSWORD` | Database password | `admin123` |
| `FERNET_KEY` | Airflow encryption | Generated value |
| `AIRFLOW_UID` | Airflow user ID | `50000` |

**⚠️ Never commit `.env` file!**

---

## 🚀 Next Steps

1. Read [README.md](README.md) for project overview
2. Review [CONTRIBUTING.md](CONTRIBUTING.md) for development guidelines
3. Check [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) for code organization
4. Start contributing! 🎉

---

## ❓ Need Help?

- 📖 Check [README.md](README.md) for detailed documentation
- 🐛 Create an issue on GitHub
- 💬 Ask team members on Slack/Discord
- 📧 Email project lead

---

**Welcome to the team! 🙌**
