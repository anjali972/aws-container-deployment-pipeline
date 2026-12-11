# AWS Container Deployment Pipeline

### End-to-End CI/CD Automation Using GitHub Actions, Docker, Docker Hub and Amazon EC2

An end-to-end DevOps project that demonstrates how to automate the testing, containerization, publishing, and deployment of a Python Flask REST API using GitHub Actions and AWS EC2.

Every push to the `main` branch triggers an automated CI/CD pipeline that tests the application, builds a Docker image, publishes it to Docker Hub, and deploys the latest version to an AWS EC2 instance.

---

## Project Overview

The objective of this project is to implement an automated deployment workflow that reduces manual intervention and demonstrates practical DevOps and cloud engineering concepts.

The application is a lightweight Flask REST API that provides basic note-management endpoints.

### Key Features

- Flask REST API with health-check functionality.
- Automated application testing using Pytest.
- Docker-based application containerization.
- Automated Docker image publishing to Docker Hub.
- CI/CD pipeline implemented using GitHub Actions.
- Automated deployment to AWS EC2 through SSH.
- Gunicorn production WSGI server.
- GitHub encrypted secrets for managing deployment credentials.

---

## Architecture

![AWS Container Deployment Pipeline Architecture](architecture.png)

### Deployment Workflow

1. **Developer:** Makes changes to the application and pushes code to GitHub.
2. **GitHub Repository:** Stores the application source code.
3. **GitHub Actions:** Automatically triggers the CI/CD workflow.
4. **Test:** Installs dependencies and executes Pytest.
5. **Build and Push:** Builds the Docker image and publishes it to Docker Hub.
6. **Deploy:** Connects to the AWS EC2 instance through SSH.
7. **AWS EC2:** Pulls the latest Docker image and replaces the existing application container.
8. **End User:** Accesses the deployed Flask API through the EC2 public endpoint.

The pipeline uses job dependencies to ensure that deployment happens only after the preceding stages succeed.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Backend application development |
| Flask | REST API framework |
| Pytest | Automated testing |
| Docker | Application containerization |
| Gunicorn | Production WSGI server |
| Git & GitHub | Version control and source code management |
| GitHub Actions | CI/CD automation |
| Docker Hub | Container image registry |
| AWS EC2 | Cloud deployment server |
| Amazon Linux 2023 | EC2 operating system |
| SSH | Remote deployment connection |

---

## Project Structure

```text
aws-container-deployment-pipeline/
│
├── .github/
│   └── workflows/
│       └── deploy.yml
│
├── docs/
│   └── screenshots/
│       ├── 01-github-repository.png
│       ├── 02-local-docker-container.png
│       ├── 03-api-health-check.png
│       ├── 04-pytest-results.png
│       ├── 05-docker-hub-image.png
│       ├── 06-github-actions-pipeline.png
│       ├── 07-aws-ec2-instance.png
│       └── 08-live-application.png
│
├── app.py
├── test_app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
├── README.md
└── architecture.png
```

---

## Application Details

The backend is developed using Flask and exposes the following REST API endpoints.

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Returns application information |
| `/health` | GET | Checks application health |
| `/notes` | GET | Retrieves available notes |
| `/notes` | POST | Creates a new note |

### Sample API Responses

**Health Check**

```json
{
  "status": "ok"
}
```

**Create a Note**

Request:

```json
{
  "text": "Learning Docker and AWS"
}
```

Response:

```json
{
  "id": 1,
  "text": "Learning Docker and AWS"
}
```

The current implementation stores notes in application memory. Persistent database storage is not included in this version.

---

## Docker Configuration

The application is packaged into a Docker image using a Dockerfile.

### Dockerfile

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]
```

### Docker Image

Docker Hub Repository:

`anjali972/aws-container-deployment`

Image tag:

`latest`

### Run Locally

Build the Docker image:

```bash
docker build -t aws-container-deployment:latest .
```

Run the container:

```bash
docker run -d --name notes-api -p 5000:5000 aws-container-deployment:latest
```

Check running containers:

```bash
docker ps
```

Test the application:

```bash
curl http://localhost:5000/health
```

---

## CI/CD Pipeline Using GitHub Actions

The CI/CD workflow is defined in:

`.github/workflows/deploy.yml`

The pipeline consists of three sequential jobs.

### 1. Test

- Checks out the repository.
- Sets up Python 3.12.
- Installs application dependencies.
- Executes automated tests using Pytest.

If the tests fail, subsequent jobs do not execute.

### 2. Build and Push

- Authenticates with Docker Hub.
- Builds the Docker image.
- Publishes the image to the Docker Hub repository.
- Uses the `latest` image tag.

### 3. Deploy

- Establishes an SSH connection to the EC2 instance.
- Pulls the latest Docker image.
- Stops and removes the existing application container.
- Starts a new container using the updated image.
- Maps EC2 host port `80` to container port `5000`.

This automates the application deployment process whenever changes are pushed to the `main` branch.

---

## AWS Infrastructure

The application is deployed on an AWS EC2 instance running Amazon Linux 2023.

### EC2 Configuration

- Operating System: Amazon Linux 2023
- Application runtime: Docker
- Container application port: 5000
- Public application port: 80
- Deployment method: SSH

### Security Group Configuration

| Protocol | Port | Purpose |
|---|---:|---|
| HTTP | 80 | Public application access |
| SSH | 22 | Remote deployment |

SSH access was configured to allow GitHub-hosted runners to connect to the EC2 instance.

**Security consideration:** Allowing SSH from `0.0.0.0/0` exposes the SSH port publicly. This is a security trade-off in the current implementation. A production deployment should use a more restrictive access strategy, such as AWS Systems Manager Session Manager or a suitably secured deployment runner.

---

## GitHub Secrets Management

Sensitive deployment credentials are stored using GitHub Actions encrypted secrets.

The following secrets are configured:

| Secret | Purpose |
|---|---|
| `DOCKERHUB_USERNAME` | Docker Hub account username |
| `DOCKERHUB_TOKEN` | Docker Hub access token |
| `EC2_HOST` | EC2 public IP address |
| `EC2_USER` | EC2 login username |
| `EC2_SSH_KEY` | EC2 private SSH key |

Credentials are referenced through GitHub's secrets mechanism rather than being hardcoded into the workflow.

Never commit private keys, access tokens, or other credentials to the repository.

---

## Project Screenshots

### 1. GitHub Repository

Shows the project repository and its source code.

![GitHub Repository](docs/screenshots/01-github-repository.png)

### 2. Local Docker Container

Demonstrates the Flask application running inside a local Docker container.

![Local Docker Container](docs/screenshots/02-local-docker-container.png)

### 3. API Health Check

Shows the successful response from the Flask health-check endpoint.

![API Health Check](docs/screenshots/03-api-health-check.png)

### 4. Pytest Results

Demonstrates successful execution of automated application tests.

![Pytest Results](docs/screenshots/04-pytest-results.png)

### 5. Docker Hub Image

Shows the published Docker image in the Docker Hub repository.

![Docker Hub Image](docs/screenshots/05-docker-hub-image.png)

### 6. GitHub Actions Pipeline

Shows the successful execution of the test, build-and-push, and deployment jobs.

![GitHub Actions Pipeline](docs/screenshots/06-github-actions-pipeline.png)

### 7. AWS EC2 Instance

Shows the EC2 instance used to host the containerized application.

![AWS EC2 Instance](docs/screenshots/07-aws-ec2-instance.png)

### 8. Live Application

Demonstrates the deployed Flask application responding through the EC2 public endpoint.

![Live Application](docs/screenshots/08-live-application.png)

---

## Challenges and Learnings

During implementation, the project provided practical experience with:

- Configuring Docker for Python applications.
- Understanding Docker images, containers, and port mapping.
- Implementing sequential CI/CD jobs using GitHub Actions.
- Managing Docker Hub authentication.
- Configuring EC2 security groups and SSH connectivity.
- Troubleshooting failed GitHub Actions deployment jobs.
- Managing sensitive credentials using encrypted secrets.
- Deploying containerized applications on AWS EC2.
- Understanding the relationship between CI, continuous delivery, and deployment automation.

---

## Future Improvements

The following enhancements can extend the project towards a more production-oriented deployment architecture:

- Replace in-memory storage with PostgreSQL or another persistent database.
- Introduce Docker image versioning using Git commit SHA.
- Implement automated rollback to a previous image.
- Integrate Trivy for Docker image vulnerability scanning.
- Configure Nginx as a reverse proxy.
- Enable HTTPS using a domain and SSL/TLS certificate.
- Replace SSH-based deployment with AWS Systems Manager.
- Introduce monitoring and logging using Amazon CloudWatch.
- Add additional API validation and automated test coverage.

---

## Conclusion

This project demonstrates an end-to-end containerized application deployment workflow using GitHub Actions, Docker, Docker Hub, and AWS EC2.

By integrating automated testing, container image publishing, and remote deployment, the implementation provides practical exposure to core DevOps practices and cloud infrastructure management.

The project establishes a foundation for exploring more advanced deployment strategies, infrastructure automation, security practices, and production-grade CI/CD architectures.

---

**Project:** AWS Container Deployment Pipeline  
**Domain:** DevOps & Cloud Computing  
**Repository:** [GitHub – AWS Container Deployment Pipeline](https://github.com/anjali972/aws-container-deployment-pipeline)