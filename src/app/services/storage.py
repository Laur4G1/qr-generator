from typing import Any, Dict
import boto3
from botocore.exceptions import ClientError

class StorageService:
    def __init__(self, table_name: str):
        self.dynamodb = boto3.resource('dynamodb')
        self.table = self.dynamodb.Table(table_name)

    def put_item(self, item: Dict[str, Any]) -> None:
        try:
            self.table.put_item(Item=item)
        except ClientError as e:
            raise Exception(f"Failed to put item: {e.response['Error']['Message']}")

    def get_item(self, key: Dict[str, Any]) -> Dict[str, Any]:
        try:
            response = self.table.get_item(Key=key)
            return response.get('Item', {})
        except ClientError as e:
            raise Exception(f"Failed to get item: {e.response['Error']['Message']}")

    def delete_item(self, key: Dict[str, Any]) -> None:
        try:
            self.table.delete_item(Key=key)
        except ClientError as e:
            raise Exception(f"Failed to delete item: {e.response['Error']['Message']}")

    def update_item(self, key: Dict[str, Any], update_expression: str, expression_attribute_values: Dict[str, Any]) -> None:
        try:
            self.table.update_item(
                Key=key,
                UpdateExpression=update_expression,
                ExpressionAttributeValues=expression_attribute_values
            )
        except ClientError as e:
            raise Exception(f"Failed to update item: {e.response['Error']['Message']}")