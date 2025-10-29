#!/bin/bash

# Set environment variables
export APP_ENV=development
export DATABASE_URL="your_database_url"
export AWS_REGION="your_aws_region"
export DYNAMODB_TABLE="your_dynamodb_table"
export SECRET_KEY="your_secret_key"

# Install dependencies
pip install -r requirements.txt

# Run the FastAPI application
uvicorn src.app.main:app --host 0.0.0.0 --port 8000 --reload