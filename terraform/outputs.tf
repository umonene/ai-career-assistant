output "instance_id" {
  description = "EC2 Instance ID"
  value       = aws_instance.career_ai.id
}

output "public_ip" {
  description = "Public IP Address"
  value       = aws_instance.career_ai.public_ip
}

output "public_dns" {
  description = "Public DNS Name"
  value       = aws_instance.career_ai.public_dns
}