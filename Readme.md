# Containerized Flask Notes API with CI/CD on AWS

A containerized Flask REST API deployed on AWS EC2 using an automated CI/CD pipeline built with GitHub Actions and Docker.

## Project Overview

This project demonstrates how to automate application testing, Docker image creation, image publishing, and deployment to an AWS EC2 instance.

Whenever new code is pushed to the `main` branch, GitHub Actions automatically executes the CI/CD pipeline.

## Architecture

![Project Architecture](docs/architecture/architecture.png)

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| Flask | REST API development |
| Pytest | Automated testing |
| Docker | Application containerization |
| Docker Hub | Docker image registry |
| GitHub | Source code management |
| GitHub Actions | CI/CD automation |
| AWS EC2 | Application hosting |
| Amazon Linux 2023 | EC2 operating system |

## Application Features

- Health-check endpoint
- Retrieve notes using GET requests
- Create notes using POST requests
- JSON-based API responses
- Automated application testing

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application information |
| GET | `/health` | Health-check endpoint |
| GET | `/notes` | Retrieve all notes |
| POST | `/notes` | Create a new note |

### Example POST Request

```json
{
  "text": "Learning Docker and CI/CD"
}
```

## CI/CD Pipeline

The pipeline is triggered whenever code is pushed to the `main` branch.

1. **Checkout:** GitHub Actions retrieves the source code.
2. **Testing:** Dependencies are installed and Pytest executes the application tests.
3. **Build:** Docker builds the application image.
4. **Push:** The image is published to Docker Hub.
5. **Deploy:** GitHub Actions connects to the EC2 instance through SSH.
6. **Run:** EC2 pulls the latest image and starts the application container.

The deployment job runs only after the image has been successfully built and published.

## Running Locally

Clone the repository:

```bash
git clone https://github.com/anjali972/devops-notes-app.git
cd devops-notes-app
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run tests:

```bash
pytest
```

Build the Docker image:

```bash
docker build -t devops-notes-app:1.0 .
```

Run the container:

```bash
docker run -d --name notes-api -p 5000:5000 devops-notes-app:1.0
```

Open:

```text
http://localhost:5000
```

Health check:

```text
http://localhost:5000/health
```

## Deployment Infrastructure

The application is deployed on an AWS EC2 instance running Amazon Linux 2023.

Docker runs the Flask application inside a container, while GitHub Actions automates deployment through SSH.

## Security Considerations

- GitHub Actions secrets are used for sensitive credentials.
- Docker Hub access uses an access token.
- The EC2 instance uses SSH authentication.
- The EC2 security group controls inbound network access.
- Private SSH keys and credentials are excluded from Git.

## Learning Outcomes

Through this project, I gained practical experience with:

- Docker image creation and container management.
- Flask REST API development.
- Automated testing using Pytest.
- CI/CD pipeline implementation using GitHub Actions.
- Publishing Docker images to Docker Hub.
- Deploying containerized applications on AWS EC2.
- Managing deployment credentials through GitHub Secrets.
- Troubleshooting deployment and SSH connectivity issues.

## Future Improvements

- Add persistent storage using a database.
- Implement HTTPS using Nginx and SSL certificates.
- Add application monitoring and logging.
- Introduce Docker image versioning and rollback.
- Improve deployment security using AWS Systems Manager.

---

**Project:** Containerized Flask App with CI/CD Pipeline on AWS  
