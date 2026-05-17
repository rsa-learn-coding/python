# AWS Container Deployment Walkthrough: Todo App

This document provides a comprehensive walkthrough of deploying a containerized Todo application using AWS services. It covers all the essential AWS services involved in the container deployment pipeline.

---

## Architecture Overview

```
Developer writes code
        │
        ▼
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│  Developer  │ -> │     ECR     │ -> │  ECS/EKS    │ -> │    ALB      │
│   writes    │    │  (registry) │    │ (runtime)   │    │ (exposure)  │
│    code     │    └─────────────┘    └─────────────┘    └─────────────┘
└─────────────┘         ▲                    ▲                   │
                        │                    │                   │
                   docker push         container runs        to users
```

### Service Roles

| Service | Role | Purpose |
|---------|------|---------|
| **ECR** | Container Registry | Stores Docker images |
| **ECS/EKS** | Container Orchestration | Runs and manages containers |
| **Fargate** | Serverless Compute | Runs containers without managing servers |
| **ALB** | Load Balancer | Distributes traffic to containers |
| **VPC/Subnets** | Networking | Provides network isolation |

---

## Step 1: Write Your Todo Application

Create a simple Flask-based Todo application.

**app.py**
```python
from flask import Flask, jsonify, request

app = Flask(__name__)
todos = []

@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify(todos)

@app.route('/todos', methods=['POST'])
def add_todo():
    todos.append(request.json['task'])
    return jsonify({'status': 'added'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
```

---

## Step 2: Create Dockerfile

Create a `Dockerfile` in your project root to containerize the application.

**Dockerfile**
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install flask
CMD ["python", "app.py"]
```

---

## Step 3: Set Up Amazon ECR (Elastic Container Registry)

Amazon ECR is a fully managed Docker container registry that stores your container images securely.

### Why Use ECR?

- **Private storage**: Images are stored within your AWS account
- **IAM integration**: Access control through AWS Identity and Access Management
- **Security features**: Image scanning, encryption at rest, vulnerability detection
- **Seamless integration**: Works natively with ECS, EKS, Lambda, and other AWS services

### Create ECR Repository (Console)

1. Navigate to Amazon ECR in the AWS Console
2. Click "Create repository"
3. Configure:
   - **Repository name**: `todo-app`
   - **Visibility**: Private
   - **Image scan on push**: Enabled
   - **Encryption**: AES-256 (default)

### Create ECR Repository (CLI)

```bash
aws ecr create-repository --repository-name todo-app --region us-east-1
```

### ECR Repository URI Format

```
123456789012.dkr.ecr.us-east-1.amazonaws.com/todo-app
```

Where:
- `123456789012` = Your AWS Account ID
- `us-east-1` = Region
- `todo-app` = Repository name

---

## Step 4: Build and Push Image to ECR

### Step 4.1: Authenticate Docker to ECR

```bash
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin 123456789012.dkr.ecr.us-east-1.amazonaws.com
```

### Step 4.2: Build the Docker Image

```bash
docker build -t todo-app .
```

### Step 4.3: Tag the Image for ECR

```bash
docker tag todo-app:latest 123456789012.dkr.ecr.us-east-1.amazonaws.com/todo-app:v1
```

### Step 4.4: Push to ECR

```bash
docker push 123456789012.dkr.ecr.us-east-1.amazonaws.com/todo-app:v1
```

Your Docker image is now stored in ECR and accessible to AWS services.

---

## Step 5: Choose Your Orchestration Platform

You have two main options for running containers on AWS:

| Feature | ECS | EKS |
|---------|-----|-----|
| **Complexity** | Simpler | More complex |
| **Learning curve** | Gentle | Kubernetes knowledge required |
| **Portability** | AWS-specific | Cloud-agnostic |
| **Ecosystem** | Limited | Large (Kubernetes ecosystem) |
| **Control** | Less | Full control |
| **Best for** | Beginners, AWS-native apps | Multi-cloud, existing K8s workloads |

---

## Option A: Deploy with Amazon ECS

ECS (Elastic Container Service) is AWS's native container orchestration platform.

### Step A.1: Create an ECS Cluster

```bash
aws ecs create-cluster --cluster-name todo-cluster
```

Or create via AWS Console:
- Navigate to ECS → Clusters → Create Cluster
- Choose "Fargate" for serverless (recommended)
- Configure VPC and subnets

### Step A.2: Register a Task Definition

A task definition specifies how your container should run.

**task-definition.json**
```json
{
  "family": "todo-app",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "256",
  "memory": "512",
  "containerDefinitions": [
    {
      "name": "todo-app",
      "image": "123456789012.dkr.ecr.us-east-1.amazonaws.com/todo-app:v1",
      "essential": true,
      "portMappings": [
        {
          "containerPort": 5000,
          "protocol": "tcp"
        }
      ]
    }
  ]
}
```

Register the task definition:
```bash
aws ecs register-task-definition --cli-input-json file://task-definition.json
```

### Step A.3: Create an ECS Service

```bash
aws ecs create-service \
  --cluster todo-cluster \
  --service-name todo-service \
  --task-definition todo-app:1 \
  --desired-count 2 \
  --launch-type FARGATE \
  --network-configuration "awsvpcConfiguration={subnets=[subnet-123,subnet-456],securityGroups=[sg-789]}" \
  --load-balancers "targetGroupArn=arn:aws:elasticloadbalancing:us-east-1:123456789012:targetgroup/todo-tg/abc,containerName=todo-app,containerPort=5000"
```

### ECS Concepts

| Concept | Description |
|---------|-------------|
| **Cluster** | Logical grouping of container instances |
| **Task Definition** | Blueprint for running containers |
| **Task** | One or more containers running together |
| **Service** | Maintains desired number of tasks |
| **Container Instance** | EC2 instance running ECS agent |

---

## Option B: Deploy with Amazon EKS

EKS (Elastic Kubernetes Service) provides managed Kubernetes.

### Step B.1: Create an EKS Cluster

```bash
aws eks create-cluster \
  --name todo-cluster \
  --role-arn arn:aws:iam::123456789012:role/EKSRole \
  --resources-vpc-config subnetIds=subnet-123,subnet-456,securityGroupIds=sg-789 \
  --kubernetes-version 1.28
```

### Step B.2: Configure kubectl

```bash
aws eks update-kubeconfig --name todo-cluster
```

### Step B.3: Create Kubernetes Manifests

**deployment.yaml**
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: todo-app
spec:
  replicas: 2
  selector:
    matchLabels:
      app: todo-app
  template:
    metadata:
      labels:
        app: todo-app
    spec:
      containers:
      - name: todo-app
        image: 123456789012.dkr.ecr.us-east-1.amazonaws.com/todo-app:v1
        ports:
        - containerPort: 5000
        resources:
          limits:
            cpu: "256m"
            memory: "512Mi"
```

**service.yaml**
```yaml
apiVersion: v1
kind: Service
metadata:
  name: todo-app
spec:
  selector:
    app: todo-app
  ports:
  - port: 80
    targetPort: 5000
  type: LoadBalancer
```

### Step B.4: Deploy to EKS

```bash
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
```

### EKS Concepts

| Concept | Description |
|---------|-------------|
| **Cluster** | Managed Kubernetes control plane |
| **Node Group** | EC2 instances running worker nodes |
| **Fargate Profile** | Serverless compute for pods |
| **Deployment** | Manages replica pods |
| **Service** | Exposes pods via load balancer |

---

## Step 6: Set Up Networking and Load Balancer

### Network Architecture

```
User Request
      │
      ▼
┌─────────────────┐
│  Application    │
│  Load Balancer  │
│      (ALB)      │
└────────┬────────┘
         │
    ┌────┴────┐
    │ Target  │  <- Health checks, traffic routing
    │ Group   │
    └────┬────┘
         │
    ┌────┴────┐
    │         │
  ECS/EKS   Pod/Task
  Service    │
         ┌───┴───┐
         │Container│
         │ :5000  │
         └────────┘
```

### Application Load Balancer (ALB)

The ALB routes external traffic to your containers:

- **Health checks**: Monitors container health
- **Traffic distribution**: Distributes across multiple containers
- **SSL termination**: Handles HTTPS
- **Path-based routing**: Route different URLs to different services

### Access Your Deployed Application

```bash
# Get ALB DNS name
aws elbv2 describe-load-balancers --names todo-alb --query "LoadBalancers[].DNSName"
```

Access your app at: `http://todo-alb-123456789.us-east-1.elb.amazonaws.com/todos`

---

## Step 7: Summary and Decision Guide

### When to Use ECS

- New to containers and want simplicity
- Already using other AWS services
- Don't need Kubernetes expertise
- Want faster time to production

### When to Use EKS

- Need Kubernetes portability
- Running multi-cloud or hybrid workloads
- Have existing Kubernetes expertise
- Need advanced Kubernetes features

### Complete Flow Summary

```
1. Write code         → Your Flask/Node/Python application
2. Containerize      → Create Dockerfile
3. Push to registry  → Amazon ECR
4. Orchestrate        → ECS or EKS
5. Scale and manage  → Fargate (serverless) or EC2
6. Expose to users   → Application Load Balancer
7. Monitor           → CloudWatch, X-Ray
```

---

## Additional AWS Services for Production

| Service | Purpose |
|---------|---------|
| **CloudWatch** | Logging and monitoring |
| **Route 53** | DNS and custom domains |
| **Certificate Manager** | SSL/TLS certificates |
| **IAM** | Access control |
| **VPC** | Network isolation |
| **CloudFormation/Terraform** | Infrastructure as Code |
| **CodePipeline** | CI/CD automation |

---

## Quick Reference Commands

```bash
# ECR
aws ecr create-repository --repository-name todo-app
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <uri>
docker push <ecr-uri>

# ECS
aws ecs create-cluster --cluster-name todo-cluster
aws ecs register-task-definition --cli-input-json file://task-def.json
aws ecs create-service --cluster todo-cluster --service-name todo-service --task-definition todo-app:1 --desired-count 2

# EKS
aws eks create-cluster --name todo-cluster
kubectl apply -f deployment.yaml
kubectl get pods
kubectl get services
```

---

*Document generated for learning purposes. AWS service specifications subject to change.*