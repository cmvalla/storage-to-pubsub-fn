
import os
import json
import functions_framework
from google.cloud import pubsub_v1

# Get environment variables
PROJECT_ID = os.environ.get("PROJECT_ID", "spanner-demo-bengal")
TOPIC_ID = os.environ.get("TOPIC_ID", "data-ingestion-topic")

publisher = pubsub_v1.PublisherClient()
topic_path = publisher.topic_path(PROJECT_ID, TOPIC_ID)

@functions_framework.cloud_event
def storage_to_pubsub(cloud_event):
    """This function is triggered by a new file in a Cloud Storage bucket.

    It publishes a message to a Pub/Sub topic.
    """
    data = cloud_event.data
    bucket = data["bucket"]
    name = data["name"]

    message = {
        "bucket": bucket,
        "name": name,
    }

    # Publish the message to the Pub/Sub topic
    publisher.publish(topic_path, json.dumps(message).encode("utf-8"))
