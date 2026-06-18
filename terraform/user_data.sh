#!/bin/bash
set -eux

dnf update -y
dnf install -y docker

systemctl enable --now docker

docker pull umonene/ai-career-assistant:latest

mkdir -p /opt/ai-career-assistant

cat > /opt/ai-career-assistant/.env <<EOF
OPENAI_API_KEY=REPLACE_THIS_ON_EC2
EOF

docker run -d \
  --name ai-career-assistant \
  -p 8502:8502 \
  --env-file /opt/ai-career-assistant/.env \
  --restart unless-stopped \
  umonene/ai-career-assistant:latest