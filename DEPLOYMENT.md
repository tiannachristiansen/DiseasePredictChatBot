# Deployment Guide

## Prerequisites
- AWS Account with IAM credentials
- Docker Hub or GitHub Container Registry account
- GitHub repository with secrets configured

## Environment Variables

Set these as GitHub Secrets in your repository:

```
AWS_ACCESS_KEY_ID
AWS_SECRET_ACCESS_KEY
AWS_REGION
S3_MODEL_BUCKET
OPENAI_API_KEY
JWT_SECRET
DATABASE_URL (for production)
DEPLOY_TOKEN
STAGING_URL
PRODUCTION_API_URL
API_KEY
SLACK_WEBHOOK
```

## CI/CD Pipeline

> **Note**: Automated CI/CD pipeline setup is a future enhancement. Currently, the deployment strategies below are manual processes. To implement automated testing, building, and deployment, set up GitHub Actions workflows or other CI/CD tools.

## Deployment Strategies

### 1. AWS App Runner (Recommended for rapid deployment)

```bash
# Create service
aws apprunner create-service \
  --service-name disease-predict-chatbot \
  --source-configuration '{"ImageRepository":{"ImageIdentifier":"ghcr.io/tiannachristiansen/disease-predict-chatbot:latest","ImageRepositoryType":"ECR_PUBLIC"}}'

# Deploy new version
aws apprunner start-deployment --service-arn <service-arn>
```

### 2. AWS EC2 with Docker

```bash
# SSH into EC2 instance
ssh -i your-key.pem ec2-user@your-instance-ip

# Pull latest image
docker pull ghcr.io/tiannachristiansen/disease-predict-chatbot:latest

# Run container
docker run -d \
  -p 80:8000 \
  --env-file .env \
  --name disease-predict \
  ghcr.io/tiannachristiansen/disease-predict-chatbot:latest
```

### 3. AWS ECS (Elastic Container Service)

Create task definition and service using CloudFormation or AWS Console.

### 4. Alternative: Railway or Render

Connect GitHub repository and auto-deploy on push to main branch.

## Database Setup

### AWS RDS PostgreSQL

```bash
# Create RDS instance
aws rds create-db-instance \
  --db-instance-identifier disease-predict-db \
  --db-instance-class db.t3.micro \
  --engine postgres \
  --master-username postgres \
  --master-user-password <secure-password> \
  --allocated-storage 20
```

### Connection

```bash
# Update DATABASE_URL in environment
DATABASE_URL=postgresql://username:password@endpoint:5432/disease_predict_db

# Run migrations
alembic upgrade head
```

## CI/CD Pipeline

### GitHub Actions Workflow

1. **On Push to main**:
   - Run tests and linting
   - Build Docker image
   - Push to registry
   - Deploy to production

2. **Weekly Model Retraining**:
   - Fetch new training data
   - Retrain Random Forest model
   - Backup to S3
   - Notify via Slack

3. **Manual Deployment**:
   - Use `workflow_dispatch` to trigger manually

## Monitoring

### CloudWatch (AWS)

```bash
# View application logs
aws logs tail /aws/apprunner/disease-predict-chatbot --follow
```

### Prometheus & Grafana

Access metrics at:
- Prometheus: http://your-domain:9090
- Grafana: http://your-domain:3000

### Health Check

```bash
# Test API health
curl https://your-api-domain/health
```

## SSL/TLS Certificate

### AWS Certificate Manager

```bash
aws acm request-certificate \
  --domain-name your-domain.com \
  --validation-method DNS
```

### CloudFront Distribution

Set up CloudFront to:
- Cache static assets
- Enable HTTPS
- Add WAF rules

## Scaling

### Auto-scaling (ECS/App Runner)

```bash
# Set minimum and maximum tasks
aws application-autoscaling register-scalable-target \
  --service-namespace ecs \
  --resource-id service/disease-predict/service \
  --scalable-dimension ecs:service:DesiredCount \
  --min-capacity 2 \
  --max-capacity 10
```

## Rollback

```bash
# Rollback to previous deployment
git revert <commit-hash>
git push origin main

# Or manually redeploy previous image tag
docker pull ghcr.io/yourusername/disease-predict-chatbot:v1.0.0
```

## Cost Optimization

- Use t3.micro instances for development
- Enable RDS backups but limit retention
- Use S3 Intelligent-Tiering for logs
- Set up CloudWatch alarms for cost anomalies

## Security Checklist

- [ ] Enable HTTPS/TLS
- [ ] Set up WAF rules
- [ ] Enable VPC security groups
- [ ] Rotate secrets regularly
- [ ] Enable CloudTrail logging
- [ ] Set up audit logs
- [ ] Enable encryption at rest (RDS)
- [ ] Use IAM roles instead of keys
