import logging
import os
import sys
import time

import boto3

# Initialize the AWS CloudWatch Logs client
client = boto3.client('logs', region_name=os.environ.get('AWS_REGION', 'us-east-1'))

# Create a log group and stream (ignore "already exists" so the script can be re-run)
log_group_name = 'my-log-group'
log_stream_name = 'my-log-stream'
for create in (
    lambda: client.create_log_group(logGroupName=log_group_name),
    lambda: client.create_log_stream(logGroupName=log_group_name, logStreamName=log_stream_name),
):
    try:
        create()
    except client.exceptions.ResourceAlreadyExistsException:
        pass


class CloudWatchHandler(logging.Handler):
    """Minimal handler that sends each record to CloudWatch Logs.

    The standard library has no CloudWatch handler (logging.handlers.CloudWatchLogHandler
    does not exist); for production use the 'watchtower' package instead.
    """

    def emit(self, record):
        try:
            client.put_log_events(
                logGroupName=log_group_name,
                logStreamName=log_stream_name,
                logEvents=[{'timestamp': int(time.time() * 1000), 'message': self.format(record)}],
            )
        except Exception:
            self.handleError(record)


# Configure logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
logger.addHandler(logging.StreamHandler(sys.stdout))
logger.addHandler(CloudWatchHandler())

# Log messages
logger.info('This is a log message.')
