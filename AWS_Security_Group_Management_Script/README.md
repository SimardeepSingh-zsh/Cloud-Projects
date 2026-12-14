# AWS Security Group Management Script

This Python script uses the Boto3 library to manage security groups in AWS.

## Features

- Create a new security group.
- Add an inbound rule to the security group.

## Requirements

- Python 3
- Boto3 library
- AWS account

## Usage

1. Configure AWS credentials the standard way (`aws configure`, `aws sso login`, environment variables or an instance role). Do not paste access keys into the script.
2. Run the script with the network that should be allowed to SSH in. Opening port 22 to `0.0.0.0/0` is refused:

   ```bash
   ALLOWED_SSH_CIDR=203.0.113.10/32 AWS_REGION=us-west-2 python aws_security_group_manager.py
   ```
