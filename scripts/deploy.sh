#!/bin/bash

# Set environment variables
export AWS_REGION="us-east-1"
export STACK_NAME="xyxy-id-service"
export ENVIRONMENT="staging"

# Deploy Terraform infrastructure
echo "Deploying infrastructure with Terraform..."
cd infra/terraform
terraform init
terraform apply -auto-approve

# Build and deploy the application
echo "Building and deploying the application..."
cd ../../
pip install -r requirements.txt
uvicorn src.app.main:app --host 0.0.0.0 --port 8000 --reload &

# Wait for the application to start
sleep 10

# Run tests
echo "Running tests..."
pytest src/tests

# Notify deployment success
echo "Deployment to $ENVIRONMENT completed successfully!"