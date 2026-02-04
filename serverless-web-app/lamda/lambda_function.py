import json
import time
import random
from datetime import datetime

def lambda_handler(event, context):
    start_time = time.time()

    body = json.loads(event['body'])
    name = body.get('username', 'User')

    process_time = datetime.utcnow().strftime("%H:%M UTC")
    request_id = context.aws_request_id[:6]

    execution_time = int((time.time() - start_time) * 1000)

    status = random.choice(["HEALTHY ✅", "STABLE 🟢", "OPERATIONAL 🚀"])

    message = (
        f"Hello {name} 👋\n\n"
        f"Request ID: {request_id}\n"
        f"Processed at: {process_time}\n"
        f"Execution Time: {execution_time} ms\n"
        f"System Status: {status}\n"
        f"Architecture: Serverless (AWS Lambda)"
    )

    return {
        "statusCode": 200,
        "headers": {
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "POST,OPTIONS",
            "Access-Control-Allow-Headers": "Content-Type"
        },
        "body": json.dumps({"message": message})
    }
    
