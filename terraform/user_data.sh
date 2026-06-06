#!/bin/bash
set -eux

dnf update -y
dnf install -y docker git

systemctl enable --now docker
usermod -aG docker ec2-user

cd /opt
git clone https://github.com/YOUR_GITHUB_umonene/ai-career-assistant.git

cd ai-career-assistant

docker build -t ai-career-assistant .

docker run -d \
  --name ai-career-assistant \
  -p 8502:8502 \
  --restart unless-stopped \
  -e OPENAI_API_KEY="REPLACE_MANUALLY_ON_EC2"
  ai-career-assistant