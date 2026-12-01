terraform {
  required_version = ">=0.13.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
  backend "s3" {
    bucket         = "lab-my-tf-state-arti2289"
    key            = "exam-task10/terraform.tfstate"
    region         = "eu-north-1"
    dynamodb_table = "lab-my-tf-lockid"
  }
}

provider "aws" {
  region = "eu-north-1"
}

variable "IMAGE_NAME" {
  type    = string
  default = "arti9/exam-task10:latest"
}

resource "aws_lightsail_container_service" "shipping_application" {
  name  = "exam-task10-app"
  power = "nano"
  scale = 1

  tags = {
    version = "1.0.0"
  }
}

resource "aws_lightsail_container_service_deployment_version" "shipping_app_deployment" {
  container {
    container_name = "shipping-application"
    image          = var.IMAGE_NAME

    ports = {
      5000 = "HTTP"
    }
  }

  public_endpoint {
    container_name = "shipping-application"
    container_port = 5000

    health_check {
      healthy_threshold   = 2
      unhealthy_threshold = 3
      timeout_seconds     = 5
      interval_seconds    = 10
      path                = "/"
      success_codes       = "200-499"
    }
  }

  service_name = aws_lightsail_container_service.shipping_application.name
}

output "app_url" {
  value = aws_lightsail_container_service.shipping_application.url
}