#!/usr/bin/env bash
# Rocky Linux 9.9 실습 전용. 설정을 변경하지 않습니다.
set -euo pipefail
case "$1" in
  174) subnet=192.0.2 ;;
  274) subnet=198.51.100 ;;
  *) echo "Usage: bash check_mgmt.sh 174|274" >&2; exit 2 ;;
esac
name=$(hostnamectl --static)
case "$name" in
  host74) me=21; peer=10; other=mgmt74 ;;
  mgmt74) me=10; peer=21; other=host74 ;;
  *) echo "Unexpected lab host: $name" >&2; exit 2 ;;
esac
dev=eth0.$1
gw=$subnet.1
addr=$subnet.$me
echo "$name   boot=$(cat /proc/sys/kernel/random/boot_id)"
nmcli -f NAME,DEVICE con show --active
ip -br -4 addr show dev "$dev"
ip -4 route show default
grep '^nameserver' /etc/resolv.conf
ip -4 -o addr show dev "$dev" | grep -Fq "inet $addr/24 "
test "$(nmcli -g GENERAL.CONNECTION device show "$dev")" = "mgmt$1"
test "$(nmcli -g vlan.id connection show "mgmt$1")" = "$1"
test "$(ip -4 route show default | wc -l)" -eq 1
ip -4 route get 203.0.113.1 | grep -Fq "via $gw dev $dev "
test "$(awk '$1=="nameserver" {print $2; exit}' /etc/resolv.conf)" = "$gw"
test "$(getent ahostsv4 "$other.lab.test" | awk 'NR==1 {print $1}')" = "$subnet.$peer"
for dst in "$gw" 203.0.113.1 "$other.lab.test"; do
  ping -c 2 -W 2 "$dst" >/dev/null
  echo "PING OK   $dst"
done
systemctl is-active --quiet sshd
systemctl is-active --quiet cockpit.socket
echo "PASS  $name  VLAN $1  $addr/24"
