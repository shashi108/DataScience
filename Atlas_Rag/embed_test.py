import boto3
import json

client = boto3.client("bedrock-runtime", region_name="ap-southeast-2")

response = client.invoke_model(
    modelId="amazon.titan-embed-text-v2:0",
    contentType="application/json",
    accept="application/json",
    body=json.dumps({
        "inputText": "Hello, this is a test sentence.",
        "dimensions": 512,       # optional: 256, 512, or 1024
        "normalize": True        # optional: normalize the output vector
    })
)

result = json.loads(response["body"].read())
embedding = result["embedding"]

print(f"Embedding dimensions: {len(embedding)}")
print(f"First 5 values: {embedding[:5]}")
