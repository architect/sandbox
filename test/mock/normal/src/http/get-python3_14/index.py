import json


def handler(event, context):
    body = event
    body["message"] = "Hello from get /python3.14 (running python3.14)"
    body["context"] = context
    return {
        "statusCode": 200,
        "headers": {"content-type": "application/json"},
        "body": json.dumps(body),
    }
