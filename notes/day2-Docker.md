# Day 2 — Docker Fundamentals

# Main Goal

Understand:

* why Docker exists
* containers
* images
* Dockerfile
* docker-compose
* Redis container workflow
* basic cleanup and storage management

---

# Why Docker Exists

Problem:
Applications may work on one machine and fail on another because:

* different Python versions
* missing dependencies
* environment mismatch
* missing services

Docker solves this by packaging:

* application
* dependencies
* runtime
* environment

into one isolated environment.

Simple Understanding:
Docker = portable application environment

---

# Important Concepts

## Docker Image

Blueprint/template of application environment.

Contains:

* code
* packages
* dependencies
* runtime
* environment setup

Image is NOT running.

Simple analogy:
Image = recipe

---

## Docker Container

Running instance created from image.

Container executes application inside isolated environment.

Simple analogy:
Container = cooked/running food

Important:
Container is created FROM image.

---

# Important Flow

Dockerfile
↓
docker build
↓
Docker Image
↓
docker run
↓
Container Execution

---

# Why Container Stopped Automatically

Container stopped because the app finished running.

```python
print("Hello from Docker container")
```

Once execution ended, the container exited automatically.

---

# WSL (Windows Subsystem for Linux)

* Docker on Windows uses WSL.
* Purpose:
  Allows Linux environment inside Windows.
* Why important:
  Most production AI systems run on Linux.
* Simple Understanding:
  Windows → WSL → Docker

---

# Terminal Commands

```bash
cd experiments   # move into folder
cd ..            # move one folder out
pwd              # show current location
ls               # list files/folders
```

---

# Important Symbols

| Symbol | Meaning           |
| ------ | ----------------- |
| ~      | home directory    |
| .      | current directory |
| ..     | parent directory  |

Examples:

```bash
cd ~/ai-product-engineering
```

```bash
docker build -t my-first-app .
```

`.` means current folder.

---

# Folder Structure

```text
ai-product-engineering/
│
├── experiments/
│     └── docker-basics/
│            ├── app.py
│            ├── Dockerfile
│            └── docker-compose.yml
```

---

# app.py

```python
print("Hello from Docker container")
```

---

# Dockerfile

```dockerfile
FROM python:3.11

WORKDIR /app

COPY . .

CMD ["python", "app.py"]
```

---

# Dockerfile Understanding

Dockerfile instructions define how the container environment is created and how the application runs.

```dockerfile
FROM python:3.11
```

* `FROM` → sets the base image
* `WORKDIR` → sets the working folder inside the container
* `COPY . .` → copies project files into the container
* `CMD` → defines the default command executed when the container starts

---

# Build Context

Docker checks current folder for:

* Dockerfile
* project files

Important:
Terminal location matters heavily.

---

# Docker Commands

```bash
docker --version                 # Shows installed Docker version
docker run hello-world           # Runs Docker test container to verify installation
docker images                    # Lists all Docker images on your system
docker ps                        # Shows currently running containers
docker ps -a                     # Shows all containers (running + stopped)
docker build -t my-first-app .   # Builds Docker image from Dockerfile in current directory
docker run my-first-app          # Runs a container from the image
docker rm container-name         # Removes a container
docker rmi image-name            # Removes a Docker image
```

---

# Docker Compose

Purpose:
Manage multiple containers together.

Simple Understanding:
docker-compose = multi-container manager

---

# docker-compose.yml

```yaml
services:
  app:
    build: .
    container_name: my-python-app

  redis:
    image: redis
    container_name: my-redis
```

---

# Compose Concepts

services: List of containers to manage
build: . # Build image from current folder
image: redis # Use Redis image from Docker Hub

---

# Run Compose

```bash
docker compose up
```

Starts:

* Python app container
* Redis container

together.

---

# Redis Understanding

Redis = fast in-memory database/cache

Used later for:

* AI memory
* caching
* queues
* sessions

Important Observation:
Redis kept running because it is a server.

---

# Logs Understanding

Docker Compose shows:

* container logs
* warnings
* runtime messages

Important:
Not every warning means failure.

---

# Cleanup Understanding

Containers:
temporary runtime objects

Images:
reusable environment templates

Good practice:
remove unused containers regularly.

---

# Storage Understanding

Docker images use:

* layers
* caching
* shared storage

Images may share common layers.

So total storage is often less than simple addition.

---

# Important Beginner Mistakes

Avoid:

* wrong folder paths
* confusing files vs folders
* unsaved files
* deleting Docker internals manually
* panicking at warnings/errors

---

# Key Learnings

* Docker solves environment inconsistency
* Images are templates
* Containers are running instances
* Dockerfile defines reproducible environments
* docker-compose manages multi-container systems
* Terminal location matters
* Infrastructure thinking is important in AI engineering
* Containers are temporary
* Images are reusable
* Docker storage management matters
