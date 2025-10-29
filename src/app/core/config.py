from pydantic import BaseSettings

class Settings(BaseSettings):
    # Application settings
    app_name: str = "xyxy ID Service"
    app_version: str = "1.0.0"
    
    # AWS settings
    aws_access_key_id: str
    aws_secret_access_key: str
    aws_region: str = "us-east-1"
    
    # DynamoDB settings
    dynamodb_table_name: str = "Employees"
    
    # Security settings
    hmac_secret_key: str
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()