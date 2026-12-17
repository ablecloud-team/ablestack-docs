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
variable "vm_id" { type = string }

data "cloudstack_zone" "selected" {
  filter {
    name  = "id"
    value = "^${var.zone_id}$"
  }
}

data "cloudstack_instance" "selected" {
  filter {
    name  = "id"
    value = "^${var.vm_id}$"
  }
}

output "inspection" {
  value = {
    zone  = data.cloudstack_zone.selected.name
    id    = data.cloudstack_instance.selected.id
    state = data.cloudstack_instance.selected.state
  }
  precondition {
    condition     = data.cloudstack_instance.selected.zone_id == data.cloudstack_zone.selected.id
    error_message = "선택한 영역에 속한 VM인지 확인하세요."
  }
}
