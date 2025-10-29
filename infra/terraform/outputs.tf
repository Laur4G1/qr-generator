output "api_gateway_url" {
  value = "${aws_api_gateway_deployment.main.invoke_url}"
}

output "dynamodb_table_name" {
  value = "${aws_dynamodb_table.employee_table.name}"
}

output "lambda_function_name" {
  value = "${aws_lambda_function.qr_generator_function.function_name}"
}

output "cloudfront_distribution_id" {
  value = "${aws_cloudfront_distribution.cdn.id}"
}

output "s3_bucket_name" {
  value = "${aws_s3_bucket.images_bucket.bucket}"
}