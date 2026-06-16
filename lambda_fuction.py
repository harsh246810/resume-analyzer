import boto3
import uuid

textract = boto3.client('textract')
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('ResumeAnalysis')

def lambda_handler(event, context):
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']

    response = textract.detect_document_text(
        Document={'S3Object': {'Bucket': bucket, 'Name': key}}
    )

    text = " ".join(
        block['Text']
        for block in response['Blocks']
        if block['BlockType'] == 'LINE'
    )

    table.put_item(
        Item={
            'ResumeID': str(uuid.uuid4()),
            'ResumeText': text
        }
    )

    return {
        'statusCode': 200,
        'body': 'Resume processed successfully'
    }