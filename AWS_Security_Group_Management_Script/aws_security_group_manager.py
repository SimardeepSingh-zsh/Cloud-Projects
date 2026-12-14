import ipaddress
import os
import sys

import boto3
from botocore.exceptions import BotoCoreError, ClientError

# Credentials come from the standard AWS chain (environment variables,
# ~/.aws/credentials, SSO or an instance role). Never hardcode access keys.
aws_session = boto3.Session(region_name=os.environ.get('AWS_REGION', 'us-west-2'))

# Create an EC2 resource object using the AWS session
ec2_resource = aws_session.resource('ec2')

def create_security_group(group_name, description):
    """
    Create a security group
    """
    try:
        security_group = ec2_resource.create_security_group(
            GroupName=group_name,
            Description=description
        )
        print(f'Security Group Created {security_group.id} in vpc {security_group.vpc_id}.')
        return security_group
    except (BotoCoreError, ClientError) as e:
        print(f'Error: {e}')
        return None

def add_inbound_rule_to_sg(security_group, cidr):
    """
    Allow SSH (TCP 22) into the security group from one trusted CIDR only.
    """
    network = ipaddress.ip_network(cidr, strict=False)
    if network.prefixlen == 0:
        raise ValueError('Refusing to open SSH to the whole internet; pass a specific CIDR such as 203.0.113.10/32')
    if network.version == 6:
        ranges = {'Ipv6Ranges': [{'CidrIpv6': str(network), 'Description': 'SSH from trusted network'}]}
    else:
        ranges = {'IpRanges': [{'CidrIp': str(network), 'Description': 'SSH from trusted network'}]}
    try:
        data = security_group.authorize_ingress(
            IpPermissions=[
                {
                    'IpProtocol': 'tcp',
                    'FromPort': 22,
                    'ToPort': 22,
                    **ranges,
                }
            ]
        )
        print('Ingress Successfully Set %s' % data)
    except (BotoCoreError, ClientError) as e:
        print(f'Error: {e}')

# Usage: ALLOWED_SSH_CIDR=203.0.113.10/32 python aws_security_group_manager.py
if __name__ == '__main__':
    allowed_cidr = os.environ.get('ALLOWED_SSH_CIDR')
    if not allowed_cidr:
        sys.exit('Set ALLOWED_SSH_CIDR to the network that may use SSH, e.g. 203.0.113.10/32')
    sg = create_security_group("test_sg", "Test security group")
    if sg is not None:
        add_inbound_rule_to_sg(sg, allowed_cidr)
