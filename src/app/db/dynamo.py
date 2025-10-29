from boto3 import resource
from botocore.exceptions import ClientError
import os

class DynamoDBClient:
    def __init__(self):
        self.table_name = os.getenv("DYNAMODB_TABLE_NAME")
        self.dynamodb = resource('dynamodb')

    def get_employee(self, employee_id):
        table = self.dynamodb.Table(self.table_name)
        try:
            response = table.get_item(Key={'employee_id': employee_id})
            return response.get('Item')
        except ClientError as e:
            print(f"Error getting employee: {e.response['Error']['Message']}")
            return None

    def put_employee(self, employee_data):
        table = self.dynamodb.Table(self.table_name)
        try:
            table.put_item(Item=employee_data)
        except ClientError as e:
            print(f"Error putting employee: {e.response['Error']['Message']}")

    def delete_employee(self, employee_id):
        table = self.dynamodb.Table(self.table_name)
        try:
            table.delete_item(Key={'employee_id': employee_id})
        except ClientError as e:
            print(f"Error deleting employee: {e.response['Error']['Message']}")