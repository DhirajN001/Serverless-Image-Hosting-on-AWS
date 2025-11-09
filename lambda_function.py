import json

def lambda_handler(event, context):
    print("S3 upload trigger received!")
    return {
        'statusCode': 200,
        'body': json.dumps('Event Triggered Successfully!')
    }
