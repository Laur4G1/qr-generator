resource "aws_iam_role" "xyxy_service_role" {
  name               = "xyxy_service_role"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action    = "sts:AssumeRole"
        Principal = {
          Service = "lambda.amazonaws.com"
        }
        Effect    = "Allow"
        Sid       = ""
      },
    ]
  })
}

resource "aws_iam_policy" "xyxy_service_policy" {
  name        = "xyxy_service_policy"
  description = "Policy for xyxy service to access DynamoDB and S3"
  
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action = [
          "dynamodb:PutItem",
          "dynamodb:GetItem",
          "dynamodb:UpdateItem",
          "dynamodb:DeleteItem",
          "dynamodb:Scan",
          "dynamodb:Query"
        ]
        Resource = "*"
        Effect   = "Allow"
      },
      {
        Action = [
          "s3:PutObject",
          "s3:GetObject",
          "s3:DeleteObject"
        ]
        Resource = "arn:aws:s3:::your-s3-bucket-name/*"
        Effect   = "Allow"
      },
      {
        Action = "logs:*"
        Resource = "*"
        Effect   = "Allow"
      }
    ]
  })
}

resource "aws_iam_role_policy_attachment" "xyxy_service_role_policy_attachment" {
  policy_arn = aws_iam_policy.xyxy_service_policy.arn
  role       = aws_iam_role.xyxy_service_role.name
}