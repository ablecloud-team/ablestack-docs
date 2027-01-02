# SLES 16.0 골든 이미지 { .gui-guide }

공식 설치 DVD에서 제작 VM을 구성합니다. 구독 등록 정보와 설치에 사용한 인증 정보는 복제본에 남기지 않습니다. 이미 승인된 QCOW2를 받았다면 [배포 및 최초 접속](#deploy)으로 이동합니다.

!!! warning "이미지 사용 범위"
    이 예시는 비공개 시험용입니다. 원본 사용권에서 허용한 환경과 기간, 실행 수량을 확인한 뒤 제작합니다. 구독 정보와 제품 키를 이미지에 포함하지 않습니다.

[Europa 게스트 호환성에서 장치와 Mold 기능 확인하기](../../releaseNote/guest-compatibility.md#linux)

## 시작 전 확인

Mold에서 **SUSE Linux Enterprise Server 16 (64-bit)** 유형을 선택할 수 있는지 확인합니다. 해당 항목이 없으면 [공통 준비 절차](../02-4.md#compatibility)에 따라 OS 목록과 KVM 매핑을 확인합니다. 이름이 비슷한 다른 유형으로 대체하면 펌웨어나 장치 구성이 달라질 수 있습니다.

아래 값은 이 예시 리비전의 식별 정보입니다. 직접 제작한 파일은 별도로 해시를 계산하고 전용 기록을 보관합니다.

| 확인 대상 | 기준값 |
| --- | --- |
| 설치 매체 예시 | `SLES-16.0-Full-x86_64-GM.install.iso` |
| 설치 매체 SHA-256 | `86dcdb8730622fab5d073a07610522bb10791a58f052eb304f88d653e1bb0d6a` |
| QCOW2 파일 | `ABLESTACK-SLES-16.0-x86_64-20261229-r1.qcow2` |
| QCOW2 SHA-256 | `d842c185d31aae6a15f26064db68fde2b8cb56e033a4972ad120007fdd8c7f97` |
| ABLESTACK Tools 제작 ISO | `ABLESTACK-Tools-sles-process-362-1a00cfa.iso` |
| Tools ISO SHA-256 | `d9e226131db496dd9ab7b6010d98ea65d4b66cae4006ad87a0b873085d3dcc01` |

Mold **이미지 → ISO**에서 위 매체를 먼저 확인합니다. [Tools v0.11.1 배포 파일](https://github.com/ablecloud-team/ablestack-qemu-exec-tools/releases/tag/v0.11.1)은 같은 버전에서도 교체될 수 있습니다. 기록한 빌드가 없으면 동일한 해시의 보관본을 찾습니다. 새 빌드로 바꿀 때는 해당 릴리즈의 `SHA256SUMS`와 호스트 패키지 호환성을 확인하고 새 리비전으로 시험합니다.

## 제작 절차 { #build }

!!! warning "제작 VM 전용 작업"
    [전용 VM 준비와 일반화 전 점검](../02-4.md#seal)을 먼저 확인합니다. 일반화로 계정과 키가 초기화되므로 업무 VM에서 실행하지 않습니다. 캡처할 VM은 종료 후 자동으로 다시 시작하지 않도록 설정합니다.

비공개 기술 평가용입니다. SUSE에서 허용한 평가 범위와 기간을 준수하세요. 개인 키와 구독 인증 정보는 템플릿에 포함하지 않습니다.

### 1. 설치 DVD 준비

SUSE 다운로드에서 SLES 16.0용 Full x86_64 설치 DVD와 해당 파일의 체크섬을 받습니다. PowerShell에서 `Get-FileHash -Algorithm SHA256 .\SLES-16.0-Full-x86_64-GM.install.iso`로 대조합니다. Mold **이미지 → ISO**에서 설치 DVD를 부팅 가능, KVM, 비공개로 등록합니다. SLES 통합 Tools ISO는 별도로 부팅 불가로 등록합니다.

### 2. 설치

Mold **컴퓨트 → 가상머신 → 가상머신 추가**에서 ISO 설치를 선택하고 SUSE Linux Enterprise Server 16 (64-bit), 4 vCPU, 6 GiB 메모리, 16 GiB SCSI 디스크 및 UEFI를 선택합니다. **콘솔 보기**에서 SUSE Linux Enterprise Server를 선택하고 허가된 평가 조건을 확인합니다. 기본 서버 환경을 사용합니다. GPT 디스크에 600 MiB FAT32 EFI 파티션을 /boot/efi로 지정합니다. 나머지는 모두 ext4 루트 /로 지정하고 뒤에 다른 파티션을 만들지 않습니다. 임시 관리자 암호를 설정하고 SSH와 NetworkManager를 켭니다.

SELinux는 Enforcing을 유지합니다. 소프트웨어 선택에서 qemu-guest-agent, cloud-init, growpart, chrony, firewalld, NetworkManager, openssh, sudo, wget, curl, e2fsprogs, python3, cloud-init-config-suse, policycoreutils, policycoreutils-python-utils 및 mokutil을 설치합니다. 설치 DVD를 분리한 뒤 UEFI Secure 모드에서 디스크로 부팅합니다. 콘솔에서 관리자 계정으로 로그인합니다. 임시 계정으로 접속했다면 `sudo -i`를 실행합니다.

### 3. Tools 설치와 시간 동기화

**ISO 연결**에서 SLES 통합 Tools ISO를 선택합니다. `lsblk -f`로 장치를 확인하고 sr0을 실제 장치에 맞춥니다.


```bash
mkdir -p /mnt/tools
mount -o ro /dev/sr0 /mnt/tools
(cd /mnt/tools && sha256sum -c SHA256SUMS) || exit 1
bash /mnt/tools/install-linux.sh --golden-image || exit 1
umount /mnt/tools
systemctl enable --now sshd firewalld NetworkManager
systemctl enable getty@tty1.service
firewall-cmd --permanent --zone=public --add-service=ssh
firewall-cmd --permanent --zone=public --remove-service=cockpit
firewall-cmd --reload
firewall-cmd --list-all
chronyc sources -n
```


설치 후 다음 부팅에 cloud-init이 실행되도록 서비스 활성화 상태를 확인합니다. SLES 16에서는 Tools가 호스트 이름 설정 중 dhcpcd를 호출하지 않도록 기본 도메인을 지정합니다.

시간원에 `#* KVM`이 나타나야 합니다. 외부 NTP는 필요하지 않습니다. Mold에서 ISO를 분리합니다.

### 4. 초기화 및 템플릿 저장

SLES 16.0의 기본 서버 설정은 새 NIC에 DHCP 연결을 만들지 않습니다. 아래 초기화 절차에서 설치기의 NIC 이름이 고정된 연결을 지우고 장치 이름과 MAC에 종속되지 않는 낮은 우선순위의 DHCP 프로필을 만듭니다.

등록한 시스템은 SUSEConnect로 구독을 해제하고 등록 정보를 정리합니다. 제작용 임시 계정과 파일을 제거합니다. 다음 명령은 제작용 VM에서만 사용하세요. 종료 후 이 VM은 다시 시작하지 않습니다.


```bash
set -eu
printf '%s\n' 'PermitRootLogin no' 'PasswordAuthentication no' 'KbdInteractiveAuthentication no' >/etc/ssh/sshd_config.d/00-ablestack-key-only.conf
restorecon /etc/ssh/sshd_config.d/00-ablestack-key-only.conf
sshd -t
if grep -qs "^baseurl=dvd:" /etc/zypp/repos.d/SLES.repo;then rm -f /etc/zypp/repos.d/SLES.repo;fi
rm -f /var/lib/zypp/AnonymousUniqueId /etc/zypp/credentials.d/SCCcredentials
test ! -s /etc/SUSEConnect || ! grep -q '^regcode:' /etc/SUSEConnect
rm -f /root/anaconda-ks.cfg /root/original-ks.cfg /root/ks-post.log /etc/ssh/sshd_config.d/01-ablestack-build.conf /etc/cloud/cloud-init.disabled /etc/NetworkManager/system-connections/*.nmconnection
rm -rf /var/log/anaconda
test ! -s /etc/pki/consumer/cert.pem
rm -f /root/seal.sh
set -eu
test -s /usr/local/sbin/ablestack-host-clock
cloud-init clean --logs --machine-id --seed || cloud-init clean --logs --seed
rm -f /home/*/.ssh/authorized_keys* /root/.ssh/authorized_keys* /etc/ssh/ssh_host_* /root/.bash_history /home/*/.bash_history
rm -f /var/lib/systemd/random-seed /var/lib/NetworkManager/*.lease /var/lib/NetworkManager/secret_key /var/lib/dhcp/*.leases* /var/lib/chrony/drift /var/lib/chrony/*.dat
rm -f /etc/netplan/*cloud-init*.yaml /etc/NetworkManager/system-connections/cloud-init* /etc/network/interfaces.d/*cloud-init*
rm -f /var/log/ablestack-clock.* /var/log/cloud-init*.log /var/log/lastlog /var/log/wtmp /var/log/btmp
find /var/log/journal -mindepth 1 -type f -delete 2>/dev/null || :
find /var/log -type f -name '*.log' -exec truncate -s 0 {} +
echo localhost >/etc/hostname
truncate -s 0 /etc/machine-id
if test ! -L /var/lib/dbus/machine-id;then rm -f /var/lib/dbus/machine-id;fi
test ! -e /var/lib/cloud/instance
ls -al /etc/netplan /etc/NetworkManager/system-connections /etc/network/interfaces.d 2>/dev/null || :
echo SEALED
# Reusable DHCP profile, independent of the installer NIC name and MAC.
install -d -m 0700 /etc/NetworkManager/system-connections
profile=/etc/NetworkManager/system-connections/ablestack-dhcp.nmconnection
(umask 077; cat >"$profile" <<'NET'
[connection]
id=ablestack-dhcp
type=ethernet
autoconnect=true
autoconnect-priority=-999
[ethernet]
[ipv4]
method=auto
[ipv6]
method=auto
NET
)
restorecon "$profile"
rm -f /etc/sysconfig/network-scripts/ifcfg-eth0 /var/lib/NetworkManager/*lease* /var/lib/NetworkManager/seen-bssids /var/lib/NetworkManager/timestamps /var/lib/NetworkManager/NetworkManager.state /etc/udev/rules.d/70-persistent-net.rules
rm -rf /var/lib/cloud/instances/* /var/lib/cloud/seed/* /var/lib/cloud/data/* /var/lib/cloud/sem/*
rm -f /var/log/secure* /var/log/messages* /var/log/audit/audit.log* /var/log/cron*
passwd -l root >/dev/null
sync
fstrim -av || :
sync
echo READY
systemctl poweroff

```


**컴퓨트 → 가상머신**에서 정지 상태를 확인합니다. **스토리지 → 볼륨**에서 제작 VM의 ROOT 볼륨을 선택해 **템플릿 생성**을 실행합니다. 운영체제는 SUSE Linux Enterprise Server 16 (64-bit), SSH 키 사용은 켜고 공개·추천·비밀번호 관리는 끕니다. 허용된 내부 보관을 위해 다운로드가 필요하면 제작용 템플릿에 한해 추출을 허용하고 **이미지 → 템플릿 → 다운로드**로 QCOW2를 저장합니다. SHA-256을 함께 보관합니다. [배포 절차](#deploy)를 따라 저장본을 다시 비공개로 등록하고 실제 새 VM에서 첫 로그인과 확장을 확인한 뒤 제작용 임시 자원을 정리합니다.

## 배포 및 최초 접속 { #deploy }

**비공개 기술 평가용입니다.** 구독 등록 정보는 포함하지 않습니다. 허가된 평가 범위에서만 사용하고 기간이 끝나면 평가용 복사본을 정리하세요. 보안 업데이트에는 사용 권한이 있는 저장소를 연결하세요.

**첫 로그인 계정은 `sles`입니다.** VM을 만들 때 선택한 SSH 공개 키와 짝을 이루는 개인 키로 접속합니다. **SSH 장애에 대비해 3단계에서 콘솔 암호도 설정하세요.** 공용 초기 비밀번호는 없습니다. 처음부터 root로 로그인하지 마세요.

이미 같은 템플릿이 Mold에 등록되어 있으면 2단계부터 시작하세요.

### 1. Mold에 템플릿 등록

1. Mold에 로그인한 뒤 VM을 만들 계정 또는 프로젝트를 선택합니다.
2. 왼쪽 **이미지 → 템플릿**에서 **로컬에서 템플릿 업로드**를 누릅니다.
3. 파일 선택 창에서 배포용 파일을 보관한 폴더의 **ABLESTACK-SLES-16.0-x86_64-20261229-r1.qcow2** 파일을 고릅니다. .sha256은 업로드하지 않습니다. 로컬 업로드 버튼이 보이지 않으면 **URL로 템플릿 등록**에서 Mold가 읽을 수 있는 임시 URL을 입력합니다.
4. 아래 표대로 입력하고 **확인**을 누릅니다.

#### 업로드 전 PC에서 파일 손상 확인

이 폴더에서 PowerShell을 열어 실행합니다. False가 나오면 업로드하지 말고 원본을 다시 확보하세요.


```powershell
$file = '.\ABLESTACK-SLES-16.0-x86_64-20261229-r1.qcow2'
(Get-FileHash -Algorithm SHA256 $file).Hash -eq ((Get-Content "$file.sha256" -First 1) -split '\s+')[0]
```


| 항목 | 선택값 |
|---|---|
| 이름 | SLES 16.0 |
| 존 | VM을 배포할 존 |
| 하이퍼바이저 / CPU 아키텍처 / 형식 | KVM / x86_64 / QCOW2 |
| 운영체제 유형 | SUSE Linux Enterprise Server 16 (64-bit) |
| SSH 키 사용 | 체크 |
| 추출 가능 / 추천 | 모두 끄기 |
| 비밀번호 관리 사용 | 체크 해제 |
| 공개 | 끄기 |

해당 OS가 없으면 관리자에게 OS 유형과 KVM 매핑 등록을 요청하세요. **이미지 → 템플릿**에서 새 항목을 열고 대상 존의 상태가 **다운로드 완료(Download Complete)** 로 바뀌면 사용할 수 있습니다. 임시 URL을 사용했다면 이제 접근을 닫으세요.

### 2. 첫 로그인용 키 준비

1. **컴퓨트 → SSH 키 쌍 → SSH 키 쌍 생성**을 엽니다. 이미 사용할 개인 키와 등록된 키 쌍이 있다면 이름을 확인한 뒤 3단계로 이동합니다.
2. 이름에 `mold-sles`를 입력합니다. **공개 키** 칸은 비우고 **확인**을 누릅니다.
3. 결과 창에서 **다운로드**를 눌러 `mold-sles.key`를 안전하게 저장한 뒤 **닫기**를 누릅니다. 개인 키는 이때만 받을 수 있습니다. 다른 사람에게 공유하지 마세요.

PC에 기존 키가 있으면 **SSH 키 쌍 생성**에서 공개 키 칸에 .pub 파일 내용 한 줄을 붙여 넣습니다. 이 경우 원래 개인 키를 사용합니다. Mold에 개인 키를 붙여 넣지 마세요.

### 3. VM별 콘솔 암호 준비

SSH를 사용할 수 없어도 Mold 콘솔에서 로그인하려면 **VM을 만들 때** 로컬 계정 암호를 설정합니다. 이 작업은 암호를 평문으로 Mold에 저장하지 않기 위한 준비입니다. 기존 Linux VM의 **컴퓨트 → 가상머신 → 해당 VM → 콘솔 보기**에서 로그인하거나 PC의 Linux 또는 WSL 터미널에서 아래 명령을 실행하고 이 VM에서만 쓸 긴 암호를 두 번 입력하세요. 원래 암호는 암호 관리자에 보관합니다.


```bash
openssl passwd -6
```


출력된 `$6$`로 시작하는 해시 전체를 복사하세요. 아래 작은따옴표 안의 `HASH_HERE`만 해시로 바꾸고, 맨 위의 #cloud-config 줄과 들여쓰기를 유지합니다. 평문 암호나 개인 키는 넣지 마세요.


```yaml
#cloud-config
ssh_pwauth: false
chpasswd:
  expire: false
  users:
    - name: sles
      password: 'HASH_HERE'
      type: hash
```


이 설정은 로컬 콘솔에서만 암호 로그인을 허용하며 SSH에는 키를 사용합니다. 사용자 데이터 열람 권한을 제한하고 해시를 다른 VM과 공유하지 마세요.

### 4. VM 생성

1. **컴퓨트 → 가상머신 → 가상머신 추가**를 누릅니다. 존을 고르고 **템플릿**에서 등록한 이름을 검색해 선택합니다. 서비스 오퍼링은 2 vCPU, 4 GiB RAM 이상을 권장합니다. 루트 디스크는 16 GiB 이상으로 지정하세요. 해당 OS가 지원하는 CPU를 사용하세요.
2. 루트 디스크는 기본 SCSI를 유지합니다. 부팅 유형은 UEFI, 부팅 모드는 Secure를 선택합니다.
3. 처음에는 DHCP와 Mold 메타데이터를 제공하는 네트워크를 사용하세요. 접속 PC에서 VM까지 통신 경로와 TCP 22 접근을 허용합니다. DHCP가 없는 L2에서는 ConfigDrive를 선택하고 콘솔에서 `nmcli device status`로 NIC 이름을 확인하세요. 예를 들어 NIC가 eth0이면 `sudo nmcli con add type ethernet ifname eth0 con-name local-static ipv4.method manual ipv4.addresses 192.0.2.40/24 connection.autoconnect-priority 100`을 실행하고 `sudo nmcli con up local-static`으로 활성화합니다. 장치명과 주소는 실제 할당값으로 바꾸세요. 외부 통신이 필요하면 게이트웨이와 DNS도 지정하세요.
4. **SSH 키 쌍**에 앞서 등록한 키를 반드시 선택합니다.
5. **확장 모드 → 사용자 데이터 → 수동 User Data 입력**을 열어 3단계의 YAML을 그대로 붙여 넣습니다. Base64로 변환하지 마세요. 기존 cloud-config가 있으면 같은 문서에 병합하세요. 첫 부팅 때 메타데이터 또는 ConfigDrive로 이 설정이 전달되어야 합니다.

6. VM 이름을 입력하고 **가상머신 시작**을 켠 채 **VM 시작**을 누릅니다. 목록에서 실행 중으로 바뀌면 VM 이름을 클릭합니다.

### 5. Mold 콘솔에서 처음 로그인하기

1. **컴퓨트 → 가상머신 → VM 이름**에서 **콘솔 보기**를 열고 첫 부팅 초기화가 끝난 뒤 Enter를 누릅니다. 게스트 IP나 SSH 연결은 필요하지 않습니다.
2. `login:`에 **sles**를 입력합니다. `Password:`에는 3단계에서 정한 **원래 암호**를 입력합니다. 입력한 문자는 화면에 나타나지 않습니다. 해시와 개인 키 암호는 로그인에 사용하지 않습니다.
3. 아래 명령으로 계정과 관리자 권한을 확인하고 IP와 SSH 서비스 상태를 점검합니다.


```bash
whoami
sudo -n id
ip -br addr
sudo systemctl status sshd --no-pager
```


관리자 작업은 `sudo -i`로 시작합니다. 완료하면 `exit`로 관리자 셸을 종료하고 다시 `exit`로 로그아웃합니다. 콘솔 창만 닫으면 로그인 세션이 남을 수 있습니다.

**이미 만든 VM에서 콘솔 암호를 설정하지 않은 경우** SSH가 가능할 때 `sudo passwd sles`로 암호를 설정하고 콘솔 로그인을 확인한 뒤 SSH를 종료하세요. 첫 부팅 이후 사용자 데이터 변경만으로는 암호가 적용되지 않습니다. 두 접속 수단이 모두 막혔다면 관리자와 복구 매체 또는 디스크 복구 절차를 진행해야 합니다.

### 6. SSH로 처음 로그인하기

Mold의 **컴퓨트 → 가상머신 → VM 이름 → NIC** 탭을 열어 접속 가능한 IP를 확인합니다. 사설망이면 VPN 등으로 해당 망에 먼저 연결하세요. 첫 부팅 초기화가 끝날 때까지 잠시 기다린 뒤 PowerShell에서 실행합니다.


```powershell
$key = "$HOME\Downloads\mold-sles.key"
$ip = Read-Host 'VM IP 주소'
ssh -o IdentitiesOnly=yes -i $key "sles@$ip"
```


다운로드 폴더가 다르거나 기존 키를 썼다면 $key에 실제 개인 키 경로를 넣습니다. 첫 연결 시 호스트 키 지문을 관리자가 확인한 값과 대조한 뒤 yes를 입력합니다. passphrase를 묻는 경우 키 생성 때 정한 암호를 입력합니다.

접속 후 아래 명령을 실행해 사용자 이름이 `sles`인지 확인하고, 관리자 작업이 필요할 때만 sudo를 사용합니다.


```bash
whoami
cloud-init status --wait
sudo -i
```


- **Permission denied (publickey)** 가 나오면 계정명, 선택한 키 쌍, 개인 키 파일을 대조하세요. 키 없이 만든 새 VM에 보존할 데이터가 없다면 키를 선택해 새로 배포합니다.
- **연결 시간 초과**가 나면 IP, VPN, 방화벽 및 보안 그룹의 TCP 22 허용 범위를 확인하세요. 사설 IP에 직접 접근할 수 없는 경우 관리자가 제공한 접속 주소와 포워딩 포트를 사용합니다.

### 필수 호스트 시간 동기화

이 이미지에는 ABLESTACK Tools v0.11.1과 KVM 호스트 시각 동기화가 설치되어 있습니다. VM 생성 시 별도 선택이나 외부 NTP 서버가 필요하지 않습니다. 게스트의 chrony가 현재 호스트의 KVM 가상 시계를 계속 읽습니다.

1. **컴퓨트 → 가상머신 → VM 이름 → 콘솔 보기**에서 로그인합니다. 첫 부팅이 완료된 뒤 아래 두 명령을 실행하세요.


```bash
sudo chronyc sources -n
sudo chronyc tracking
```


2. 원본 목록의 `#* KVM`과 `Leap status : Normal`을 확인합니다. 부팅 직후 `#?`가 표시되면 1분 뒤 다시 확인하세요. 100ms를 넘는 편차는 역방향으로도 조정될 수 있습니다.
3. 계속 선택되지 않으면 운영 투입을 보류하세요. `sudo modprobe ptp_kvm`과 `cat /sys/class/ptp/ptp*/clock_name`으로 KVM virtual PTP 장치를 확인합니다. 커널을 바꿨다면 해당 커널용 모듈을 확인하세요. 다른 시간 서비스와 중복 실행하지 마세요.
4. 설정 복구가 필요할 때만 VM의 **ISO 연결**에서 ABLESTACK-Tools-sles-process-362-1a00cfa.iso를 선택합니다. 콘솔에서 `lsblk -f`로 Tools 장치를 찾아 `sudo mkdir -p /mnt/tools`, `sudo mount -o ro /dev/sr0 /mnt/tools`, `sudo bash /mnt/tools/host-clock.sh enable-step` 순서로 실행합니다. /dev/sr0는 실제 장치로 바꾸고 ConfigDrive는 유지하세요. 상태를 다시 확인하고 `sudo umount /mnt/tools` 후 **ISO 분리**를 누릅니다.

### 기본 방화벽과 수신 포트

firewalld를 사용합니다. public 영역에서 SSH(TCP 22)와 DHCPv6 클라이언트(UDP 546)를 허용합니다. Cockpit 서비스는 열지 않습니다. SSH 원본 IP는 Mold 네트워크 정책에서 관리자 주소로 제한하세요.

| 포트 | 서비스 | 수신 범위 | 권장 접근 범위 |
|---|---|---|---|
| TCP 22 | SSH 공개 키 로그인 | IPv4·IPv6 모든 인터페이스 | 관리자 IP 또는 관리망 |

시각 동기화에는 KVM 가상 PTP를 사용합니다. chrony의 UDP 323 관리 포트는 루프백에서만 수신합니다. DHCP를 사용하면 클라이언트가 UDP 68 또는 546을 추가로 사용할 수 있습니다. 별도 외부 포트 포워딩은 필요 없습니다.

**Mold → 네트워크 → 대상 네트워크**에서 연결된 보안 그룹, 네트워크 ACL 또는 공인 IP의 방화벽 규칙을 확인합니다. 네트워크 유형에 따라 외부 방화벽에서 제어할 수도 있습니다. SSH만 필요하면 관리자 주소에서 오는 TCP 22만 허용하세요. **컴퓨트 → 가상머신 → VM 이름 → 콘솔 보기**와 QEMU 게스트 에이전트를 위해 VM에 포트를 추가로 열 필요는 없습니다. 설치 후 콘솔에서 **sudo ss -lntup**으로 현재 수신 상태를 확인할 수 있습니다.

### 나중에 루트 디스크 늘리기

데이터를 백업한 뒤 Mold의 **스토리지 → 볼륨**에서 VM 이름과 ROOT 유형을 대조합니다. 해당 볼륨의 **볼륨 크기 변경**을 눌러 더 큰 용량을 지정하고 **확인**을 누릅니다. 작업 완료 후 **컴퓨트 → 가상머신 → VM 이름**에서 재부팅합니다. 다시 로그인해 `lsblk`와 `df -h /`로 늘어난 공간을 확인하세요. cloud-init이 마지막 파티션인 `/dev/sda2`와 ext4 루트를 확장합니다. 문제가 있으면 `sudo cloud-init status --long`과 `sudo grep -E "growpart|resizefs" /var/log/cloud-init.log`를 확인하세요.

### Mold에서 프로세스 확인

**컴퓨트 → 가상머신 → 대상 VM → 프로세스**에서 목록을 새로 고칩니다. 목록이 비어 있으면 콘솔에서 ABLESTACK Tools와 게스트 에이전트가 실행 중인지 확인하세요. 조회된 항목 중 관리 대상으로 등록하고 승인한 프로세스만 제어합니다. 재시작이나 종료 전에는 대상과 서비스 영향을 확인하세요.

## 배포 결과 검증 { #verify }

**검증 범위** — KVM 에이전트의 게스트별 가상 장치 구성을 갱신한 뒤 새 VM을 배포해 Mold에서 실행 중 상태를 확인했습니다. ConfigDrive에 VM별 초기 설정을 전달하고 콘솔에서 로그인과 커널 버전, 루트 파일시스템을 확인했습니다. 프로세스 조회에서 132개 항목을 반환했습니다. 수량은 시험 시점의 값이며 목록 조회와 프로세스 제어는 별도로 검사합니다.

이 문서의 제작 절차는 해당 이미지의 제작 기록을 기준으로 정리했습니다. 위 결과는 보관한 파일의 무결성을 확인하고 Mold에서 재현한 범위입니다. 설치 원본부터의 신규 제작과 모든 인수 시험을 완료했다는 의미는 아닙니다.

### 등록 상태 확인

Mold에서 등록한 템플릿의 OS 유형과 준비 상태를 파일의 제작 기록과 대조합니다.


![SLES 16.0 템플릿의 KVM 매핑과 준비 상태](../../assets/images/practice/golden/t30.png){ .gui-screen loading=lazy }


### 배포 설정과 결과 확인

가상머신 상세 화면에서 템플릿과 OS 유형을 확인합니다. 펌웨어와 게스트 장치가 제작 기준과 다른 경우에는 입력값과 호스트 지원 범위를 먼저 점검합니다.


![SLES 16.0 배포 대상 템플릿과 OS 유형](../../assets/images/practice/golden/vm30.png){ .gui-screen loading=lazy }


![SLES 16.0 가상머신의 CPU 아키텍처와 부팅 옵션](../../assets/images/practice/golden/mode30.png){ .gui-screen loading=lazy }


![SLES 16.0 최초 배포 VM의 Mold 상태](../../assets/images/practice/golden/state30.png){ .gui-screen loading=lazy }


![SLES 16.0 에이전트 갱신 후 재배포 상태](../../assets/images/practice/golden/retry30.png){ .gui-screen loading=lazy }


![콘솔에서 로그인 계정과 커널 버전, 루트 파일시스템을 확인한 결과](../../assets/images/practice/golden/verified30.png){ .gui-screen loading=lazy }


![Mold의 프로세스 탭에서 목록을 조회한 결과](../../assets/images/practice/golden/proc30.png){ .gui-screen loading=lazy }


### 운영 승인 전 확인

[공통 검증표](../02-4.md#acceptance)에 따라 콘솔 로그인과 네트워크를 나누어 확인합니다. 사용권이 허용하는 별도 VM에서 키와 시스템 식별자의 독립성, 시간 동기화, 게스트 도구, 디스크 확장과 재부팅 후 데이터 보존 여부를 확인합니다. 지원하지 않는 항목은 사유와 함께 기록합니다.

[골든 이미지 관리로 돌아가기](../02-4.md) · [Mold 템플릿 관리](../../admin-guide/mold/mold-admin-guide-image-template.md)
