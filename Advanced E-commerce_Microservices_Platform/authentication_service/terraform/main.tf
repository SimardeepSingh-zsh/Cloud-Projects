provider "aws" {
  region = var.region
}

# Look up the AMI so the configuration works in whichever region var.region
# selects (AMI IDs differ per region).
data "aws_ami" "al2023" {
  most_recent = true
  owners      = ["amazon"]

  filter {
    name   = "name"
    values = ["al2023-ami-2023.*-x86_64"]
  }
}

resource "aws_instance" "example" {
  ami           = data.aws_ami.al2023.id
  instance_type = "t2.micro"

  # Require IMDSv2 tokens so an SSRF bug cannot read instance credentials.
  metadata_options {
    http_endpoint = "enabled"
    http_tokens   = "required"
  }

  root_block_device {
    encrypted = true
  }

  tags = {
    Name = "example-instance"
  }
}
