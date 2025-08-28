# Chemical Inventory & Reporting System (CIR)

A mini SDS Chemical Inventory & Reporting System built with **FastAPI**, **SQLAlchemy ORM**, **Alembic**, and **asyncpg**. 

## Key Features

### API Endpoints (Hybrid: ORM + asyncpg)

#### Chemicals
- `POST /chemicals/` → Create a new chemical (ORM)
- `GET /chemicals/` → Read all chemicals (ORM)
- `GET /chemicals/{id}` → Read chemical by id (asyncpg)
- `PUT /chemicals/{id}` → Update a chemical (ORM)
- `DELETE /chemicals/{id}` → Delete a chemical (ORM)

#### Inventory Logs
- `POST /chemicals/{id}/log` → Create a log entry (ORM)
- `GET /chemicals/{id}/logs` → Read all logs for a chemical (asyncpg)

### Environment Support
- **Local Development**: Python 3.13 + Local PostgreSQL
- **Docker Compose**: Containerized deployment
- **Azure PostgreSQL**: Cloud database support

## Quick Start

### Option 1: Automated Docker Setup (Recommended)

```bash
# Clone the repository
git clone <repository-url>
cd cir-backend

# Run one-command setup
./run.sh
```

**That's it!** The script will:
- Build and start Docker containers
- Run database migrations automatically
- Start the FastAPI application
- Verify everything is working

### Access Your Application
- **API**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **PostgreSQL**: localhost:5432 (user: `cir`, password: `cir`, db: `cir`)

## Docker Architecture

### Services
- **API Service**: FastAPI application with auto-migrations
- **Database Service**: PostgreSQL 15 with health checks
- **Automated Setup**: One-command deployment

### Container Features
- Automatic Alembic migrations on startup
- Environment-based configuration
- Health monitoring and dependency management
- Volume persistence for database data

## Development Setup

### Local Development (Python 3.13)

1. **Create conda environment:**
   ```bash
   conda create -n cir-backend python=3.13
   conda activate cir-backend
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Setup PostgreSQL and environment:**
   ```bash
   # Install PostgreSQL
   sudo apt update && sudo apt install postgresql postgresql-contrib
   
   # Create database
   sudo -u postgres createdb cir
   sudo -u postgres createuser cir -P  # Enter password: cir
   
   # Configure environment
   echo "ENVIRONMENT=local" > .env
   ```

4. **Run migrations and start:**
   ```bash
   alembic upgrade head
   uvicorn app.main:app --reload
   ```

### Manual Docker Setup

```bash
# Build and start services
docker-compose build
docker-compose up -d

# Check status
docker-compose ps
docker-compose logs -f
```

## Configuration

### Environment Variables (.env)

The application automatically detects the environment and uses appropriate database settings:

```env
# Environment selector
ENVIRONMENT=local  # Options: local, docker, azure

# Database URLs
DATABASE_URL_LOCAL=postgresql+asyncpg://cir:cir@localhost:5432/cir
DATABASE_URL_DOCKER=postgresql+asyncpg://cir:cir@db:5432/cir
DATABASE_URL_AZURE=postgresql+asyncpg://<user>:<pass>@<host>:5432/<db>
```

### Switching Environments

**Local Development:**
```env
ENVIRONMENT=local
```

**Docker Deployment:**
```env
ENVIRONMENT=docker
```

**Azure PostgreSQL:**
```env
ENVIRONMENT=azure
DATABASE_URL_AZURE=postgresql+asyncpg://your-user:your-pass@your-host:5432/your-db
```

## Testing the API

### Using Interactive Documentation
Visit http://localhost:8000/docs for Swagger UI interface.

### Using curl Commands

```bash
# Create a chemical
curl -X POST "http://localhost:8000/chemicals/" \
     -H "Content-Type: application/json" \
     -d '{"name": "Sodium Chloride", "cas_number": "7647-14-5", "quantity": 100.0, "unit": "kg"}'

# Get all chemicals
curl "http://localhost:8000/chemicals/"

# Get specific chemical (uses asyncpg)
curl "http://localhost:8000/chemicals/1"

# Create a log entry
curl -X POST "http://localhost:8000/chemicals/1/log" \
     -H "Content-Type: application/json" \
     -d '{"action_type": "add", "quantity": 50.0}'

# Get all logs for a chemical (uses asyncpg)
curl "http://localhost:8000/chemicals/1/logs"
```

## Architecture

### Hybrid Database Access
- **SQLAlchemy ORM**: Used for CREATE, UPDATE, DELETE operations
- **Direct asyncpg**: Used for optimized READ operations
- **Automatic Migrations**: Alembic handles schema changes

## Troubleshooting

### Common Issues

**Docker Permission Denied:**
```bash
sudo usermod -aG docker $USER
newgrp docker
```

**Port Already in Use:**
```bash
sudo docker-compose down
sudo lsof -ti:8000 | xargs kill -9
```

**Database Connection Issues:**
```bash
# Check services
docker-compose ps

# View logs
docker-compose logs db
docker-compose logs api
```

**Reset Database:**
```bash
docker-compose down -v  # Removes volumes
docker-compose up -d
```

### Useful Commands

```bash
# View all containers
docker-compose ps

# Follow logs
docker-compose logs -f api

# Access database
docker-compose exec db psql -U cir -d cir

# Rebuild everything
docker-compose down && docker-compose build && docker-compose up -d
```

---

**Ready to deploy!** Run `./run.sh` and start building amazing chemical inventory applications!
