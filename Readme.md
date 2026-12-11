# AWS Container Deployment Pipeline

### End-to-End CI/CD Automation | Docker | GitHub Actions | AWS EC2

An automated application deployment pipeline that demonstrates how to build, test, containerize, publish, and deploy a Python Flask application to AWS EC2 using Docker and GitHub Actions.

The project implements a continuous integration and continuous deployment (CI/CD) workflow that automates application delivery whenever changes are pushed to the main branch.

---

## Architecture

![AWS Container Deployment Pipeline Architecture](architecture.png)

## Project Overview

This project demonstrates an automated deployment workflow using modern DevOps tools and cloud infrastructure.

Instead of manually deploying application updates, the pipeline automates the entire process:

- Source code management using GitHub.
- Automated application testing using Pytest.
- Docker image creation.
- Publishing container images to Docker Hub.
- Remote deployment to AWS EC2 using SSH.
- Running the application inside a Docker container.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend application development |
| Flask | REST API framework |
| Pytest | Automated testing |
| Docker | Application containerization |
| Docker Hub | Container image registry |
| Git & GitHub | Version control and source code management |
| GitHub Actions | CI/CD automation |
| AWS EC2 | Cloud infrastructure |
| Amazon Linux 2023 | EC2 operating system |
| Linux | Server administration |

## CI/CD Workflow

The pipeline is triggered automatically whenever code is pushed to the `main` branch.

### Pipeline Stages

**1. Source Code Management**
- Application source code is maintained in GitHub.
- GitHub Actions detects new commits pushed to the main branch.

**2. Continuous Integration – Testing**
- GitHub Actions checks out the repository.
- Python dependencies are installed.
- Pytest executes automated application tests.
- The pipeline proceeds only if the tests pass.

**3. Docker Build**
- Docker builds an image using the project's Dockerfile.
- Application dependencies and source code are packaged into the image.

**4. Image Publishing**
- GitHub Actions authenticates with Docker Hub.
- The