terraform {
  required_providers {
    cloudstack = {
      source  = "ablecloud-team/ablestack"
      version = "= 0.2.0"
    }
  }
}

provider "cloudstack" {}

variable "zone_id" { type = string }
variable "offering_id" { type = string }
variable "template_id" { type = string }
variable "network_id" { type = string }
variable "lab_name" {
  type = string
  validation {
    condition     = can(regex("^docs-[a-z0-9-]{3,30}$", var.lab_name))
    error_message = "시험용 VM은 docs-로 시작하는 고유한 이름을 사용합니다."
  }
}

resource "cloudstack_instance" "lab" {
  name             = var.lab_name
  display_name     = var.lab_name
  zone             = var.zone_id
  service_offering = var.offering_id
  template         = var.template_id
  network_id       = var.network_id
  start_vm         = true
  expunge          = false
}

output "vm_id" {
  value = cloudstack_instance.lab.id
}
