from datetime import datetime, timedelta
import uuid
import hashlib
import os
import boto3
from botocore.exceptions import ClientError

class TokenService:
    def __init__(self, dynamo_table_name):
        self.dynamo_client = boto3.resource('dynamodb')
        self.table = self.dynamo_client.Table(dynamo_table_name)

    def create_token(self, employee_id):
        token = self._generate_token()
        expiration_time = self._get_expiration_time()
        self._store_token(token, employee_id, expiration_time)
        return token

    def _generate_token(self):
        return str(uuid.uuid4())

    def _get_expiration_time(self):
        return datetime.utcnow() + timedelta(days=30)

    def _store_token(self, token, employee_id, expiration_time):
        try:
            self.table.put_item(
                Item={
                    'token': token,
                    'employee_id': employee_id,
                    'expiration_time': expiration_time.isoformat(),
                    'status': 'active'
                }
            )
        except ClientError as e:
            raise Exception(f"Error storing token: {e.response['Error']['Message']}")

    def resolve_token(self, token):
        try:
            response = self.table.get_item(Key={'token': token})
            item = response.get('Item')
            if item and self._is_token_valid(item):
                return item['employee_id']
            return None
        except ClientError as e:
            raise Exception(f"Error resolving token: {e.response['Error']['Message']}")

    def _is_token_valid(self, item):
        expiration_time = datetime.fromisoformat(item['expiration_time'])
        return item['status'] == 'active' and expiration_time > datetime.utcnow()

    def revoke_token(self, token):
        try:
            self.table.update_item(
                Key={'token': token},
                UpdateExpression='SET #status = :inactive',
                ExpressionAttributeNames={'#status': 'status'},
                ExpressionAttributeValues={':inactive': 'inactive'}
            )
        except ClientError as e:
            raise Exception(f"Error revoking token: {e.response['Error']['Message']}")