variable "aws_region" {
  description = "The AWS region to deploy resources"
  type        = string
  default     = "us-east-1"
}

variable "dynamodb_table_name" {
  description = "The name of the DynamoDB table for storing employee data"
  type        = string
  default     = "EmployeeData"
}

variable "s3_bucket_name" {
  description = "The name of the S3 bucket for storing QR code images"
  type        = string
}

variable "cloudfront_distribution" {
  description = "The CloudFront distribution ID for serving static content"
  type        = string
}

variable "lambda_function_role" {
  description = "The IAM role for the Lambda function"
  type        = string
}

variable "api_gateway_stage" {
  description = "The stage name for the API Gateway"
  type        = string
  default     = "prod"
}

variable "token_expiration_minutes" {
  description = "The expiration time for tokens in minutes"
  type        = number
  default     = 60
}

variable "hmac_secret_key" {
  description = "The secret key for HMAC signing"
  type        = string
}