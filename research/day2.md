# Day 2 — Research Notes

## Research Topic

Docker vs Virtual Machines in AI Deployments

---

## Why AI Systems Break Easily

AI systems depend heavily on:

* exact Python versions
* CUDA/GPU compatibility
* ML libraries
* dependency versions
* runtime configurations

Small mismatches can break inference, embeddings, APIs, or model execution.

Docker solves this by creating reproducible environments.

---

## Docker vs Virtual Machines

| Docker Containers        | Virtual Machines                 |
| ------------------------ | -------------------------------- |
| Lightweight              | Heavy                            |
| Share host OS kernel     | Separate full OS                 |
| Fast startup             | Slow startup                     |
| Lower RAM/CPU usage      | Higher resource usage            |
| Easier scaling           | Resource intensive               |
| Better for microservices | Better for complete OS isolation |

---

## Why Docker Became Important in AI

AI systems require:

* consistent environments
* reproducibility
* scalable deployments
* dependency management
* cloud compatibility

Docker packages code, runtime, dependencies, and environment together into portable containers.

---

## Why Docker is Faster Than VMs

Docker containers share the host operating system kernel, so they avoid running separate operating systems like VMs. This reduces RAM usage, CPU overhead, and startup time.

---

## Why Fast Startup Matters in AI Inference

Fast container startup helps:

* autoscaling APIs
* handling traffic spikes
* faster deployments
* distributed inference systems
* cloud-based AI services

---

## Why AI Startups Use Docker

Docker improves:

* deployment consistency
* team collaboration
* reproducible development environments
* portability across systems
* infrastructure management

It reduces “works on my machine” issues significantly.

---

## Containers and Microservices

Modern AI products usually contain:

* backend APIs
* Redis
* vector databases
* workers
* inference servers

Containers isolate each service independently, making scaling and management easier.

---

## Key Learnings

* AI systems are highly environment-dependent
* Docker containers are lightweight and scalable
* Containers simplify AI deployments
* Docker improves reproducibility and consistency
* Microservice architectures rely heavily on containers
* Infrastructure knowledge is important in AI Product Engineering
