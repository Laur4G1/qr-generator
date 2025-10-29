# Deployment Instructions for xyxy-id-service

## Prerequisites
- AWS account with appropriate permissions to create resources.
- AWS CLI installed and configured.
- Terraform installed (if using Terraform for infrastructure).
- Docker installed (if using Docker for local development).

## Environment Variables
Create a `.env` file based on the `.env.template` provided in the root directory. Ensure to fill in the necessary values for your environment.

## Infrastructure Setup
### Using Terraform
1. Navigate to the `infra/terraform` directory.
2. Initialize Terraform:
   ```bash
   terraform init
   ```
3. Review the planned actions:
   ```bash
   terraform plan
   ```
4. Apply the configuration to provision the resources:
   ```bash
   terraform apply
   ```

### Using CloudFormation
1. Navigate to the `infra/cloudformation` directory.
2. Deploy the CloudFormation stack using the AWS CLI:
   ```bash
   aws cloudformation create-stack --stack-name xyxy-id-service --template-body file://template.yml --parameters ParameterKey=YourParameter,ParameterValue=YourValue
   ```

## Application Deployment
### Docker Deployment (Optional)
1. Build the Docker image:
   ```bash
   docker build -t xyxy-id-service .
   ```
2. Run the Docker container:
   ```bash
   docker run -d -p 8000:8000 --env-file .env xyxy-id-service
   ```

### Direct Deployment to AWS
1. Navigate to the `scripts` directory.
2. Run the deployment script:
   ```bash
   ./deploy.sh
   ```

## Post-Deployment
1. Verify that the application is running by accessing the endpoint:
   ```
   http://<your-aws-endpoint>:8000
   ```
2. Check the logs in CloudWatch for any errors or issues.

## Security Considerations
- Ensure that IAM roles have the least privilege necessary for the application to function.
- Store sensitive information in AWS Secrets Manager and reference them in your application.
- Regularly review and rotate access keys and secrets.

## Maintenance
- Monitor application performance and logs using AWS CloudWatch.
- Regularly update dependencies and apply security patches.

## Troubleshooting
- Check CloudWatch logs for any runtime errors.
- Ensure that all environment variables are correctly set in the `.env` file.
- Verify that the necessary AWS resources are provisioned and accessible.

## Conclusion
Following these steps will help you successfully deploy the xyxy-id-service application to AWS. For further assistance, refer to the README.md for detailed setup instructions or consult the AWS documentation.