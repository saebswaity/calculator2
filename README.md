# 🧮 Calculator Application - Docker Compose Edition

A full-stack calculator application using **Flask (Python)** backend and **Node.js + Express** frontend, both running in Docker containers orchestrated by Docker Compose.

## 🚀 Quick Start (Docker Compose Only)

### Prerequisites
- **Docker Desktop** installed and running
- **Docker Compose** (comes with Docker Desktop)

### One-Command Setup

```bash
# Clone or navigate to the project directory
cd "c:/Users/iQraa/Desktop/DEV/curosor learning/Docker tut"

# Start the entire application
docker-compose up --build
```

That's it! The application will be available immediately.

### Access Your Calculator

Once containers are running, access these URLs:

- **Calculator Interface**: http://localhost:7983
- **Backend API**: http://localhost:6832
- **Backend Health Check**: http://localhost:6832/health

### Stop the Application

```bash
# Stop all services
docker-compose down

# Stop and remove volumes (clean start)
docker-compose down -v
```

## 🏗️ Architecture

```
┌─────────────────┐    HTTP     ┌─────────────────┐
│   Frontend      │◄──────────►│    Backend      │
│  Node.js:7983   │   REST API  │   Flask:6832    │
│   Container     │             │   Container     │
└─────────────────┘             └─────────────────┘
        │                                │
        └──────────────┬─────────────────┘
                       │
                Docker Network
```

## 🧮 Calculator Features

- **6 Operations**: `+`, `-`, `×`, `÷`, `^`, `%`
- **Real-time Validation**: Input validation and error handling
- **Responsive Design**: Works on desktop and mobile
- **Health Monitoring**: Automatic service health checks
- **Error Handling**: Division by zero, invalid inputs

## 🔧 Docker Compose Commands

### Development Mode
```bash
# Build and run with logs
docker-compose up --build

# Run in background (detached)
docker-compose up -d --build

# View logs
docker-compose logs -f

# View specific service logs
docker-compose logs -f backend
docker-compose logs -f frontend
```

### Production Mode
```bash
# Use production build
docker-compose -f docker-compose.yml up -d

# Check service status
docker-compose ps
```

### Maintenance
```bash
# Restart specific service
docker-compose restart backend

# Rebuild specific service
docker-compose build frontend

# Clean rebuild everything
docker-compose down -v --rmi all
docker-compose up --build
```

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Check port usage
netstat -tulpn | grep :6832
netstat -tulpn | grep :7983

# Kill processes using ports
# Windows:
netstat -ano | findstr :6832
taskkill /PID <PID_NUMBER> /F
```

### Container Issues
```bash
# View container logs
docker-compose logs backend
docker-compose logs frontend

# Enter running container
docker-compose exec backend bash
docker-compose exec frontend sh

# Check container health
docker-compose ps
```

### Performance Issues
```bash
# Clear Docker cache
docker system prune -a

# Rebuild without cache
docker-compose build --no-cache --pull
docker-compose up --force-recreate
```

## 📊 API Endpoints

### Backend (Port 6832)
- `GET /` - Service information
- `GET /health` - Health check
- `POST /calculate` - Perform calculation

### Frontend (Port 7983)
- `GET /` - Calculator interface
- `GET /api/health` - Frontend health
- `POST /api/calculate` - Calculator proxy

### Calculation Request/Response

**Request:**
```json
{
  "operation": "add",
  "num1": 10,
  "num2": 5
}
```

**Response:**
```json
{
  "result": 15,
  "operation": "add",
  "num1": 10,
  "num2": 5,
  "expression": "10 add 5 = 15"
}
```

## 🛠️ Technologies

### Backend Stack
- **Python 3.11** + **Flask** - Web API
- **Flask-CORS** - Cross-origin support

### Frontend Stack  
- **Node.js 18** + **Express.js** - Web server
- **Vanilla JavaScript** - UI logic
- **Modern CSS** - Responsive design

### DevOps
- **Docker** - Containerization
- **Docker Compose** - Service orchestration
- **Health Checks** - Service monitoring

## 🏃‍♂️ Common Workflows

### Daily Development
```bash
# Start working
docker-compose up --build

# Test calculations at http://localhost:7983

# Stop when done
docker-compose down
```

### Code Changes
```bash
# Backend changes - rebuild only backend
docker-compose build backend
docker-compose up -d backend

# Frontend changes - rebuild only frontend  
docker-compose build frontend
docker-compose up -d frontend
```

### Debugging
```bash
# View live logs
docker-compose logs -f

# Check service health
curl http://localhost:6832/health
curl http://localhost:7983/api/health

# Inspect containers
docker-compose exec backend python --version
docker-compose exec frontend node --version
```

## 📁 Project Structure

```
c:/Users/iQraa/Desktop/DEV/curosor learning/Docker tut/
├── backend/
│   ├── app.py              # Flask calculator API
│   ├── requirements.txt    # Python dependencies
│   └── Dockerfile         # Backend container
├── frontend/
│   ├── server.js          # Express server
│   ├── package.json       # Node.js dependencies  
│   ├── Dockerfile         # Frontend container
│   └── public/
│       └── index.html     # Calculator UI
├── docker-compose.yml     # Service orchestration
└── README.md             # This file
```

---

**🎯 That's it! One command `docker-compose up --build` gets you a fully functional calculator with Flask backend and Node.js frontend running in isolated Docker containers.**