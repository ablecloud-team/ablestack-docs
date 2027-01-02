# Ubuntu Server 22.04 LTS 골든 이미지 { .gui-guide }

배포판의 클라우드 이미지를 제작 VM으로 부팅해 조직의 표준 패키지와 게스트 도구를 설치합니다. 복제할 때마다 로그인 키와 시스템 식별자가 새로 생성되도록 초기화합니다. 이미 승인된 QCOW2를 받았다면 [배포 및 최초 접속](#deploy)으로 이동합니다.

[Europa 게스트 호환성에서 장치와 Mold 기능 확인하기](../../releaseNote/guest-compatibility.md#linux)

## 시작 전 확인

Mold에서 **Ubuntu 22.04 LTS** 유형을 선택할 수 있는지 확인합니다. 해당 항목이 없으면 [공통 준비 절차](../02-4.md#compatibility)에 따라 OS 목록과 KVM 매핑을 확인합니다. 이름이 비슷한 다른 유형으로 대체하면 펌웨어나 장치 구성이 달라질 수 있습니다.

아래 값은 이 예시 리비전의 식별 정보입니다. 직접 제작한 파일은 별도로 해시를 계산하고 전용 기록을 보관합니다.

| 확인 대상 | 기준값 |
| --- | --- |
| QCOW2 파일 | `ABLESTACK-UbuntuServer-22.04-LTS-amd64-20261225-r1.qcow2` |
| QCOW2 SHA-256 | `a2cfce97a3b0d59e565b76242a4802043c1f789694b7b762fb6dea7841695ac0` |
| ABLESTACK Tools 제작 ISO | `ABLESTACK-Tools-ubuntu-process-314-2f3ddfb.iso` |
| Tools ISO SHA-256 | `aa0b38e6ca233e855dd22fcd84cb25360e28d3cf228f2b218528515e89837a45` |

Mold **이미지 → ISO**에서 위 매체를 먼저 확인합니다. [Tools v0.11.1 배포 파일](https://github.com/ablecloud-team/ablestack-qemu-exec-tools/releases/tag/v0.11.1)은 같은 버전에서도 교체될 수 있습니다. 기록한 빌드가 없으면 동일한 해시의 보관본을 찾습니다. 새 빌드로 바꿀 때는 해당 릴리즈의 `SHA256SUMS`와 호스트 패키지 호환성을 확인하고 새 리비전으로 시험합니다.

## 제작 절차 { #build }

!!! warning "제작 VM 전용 작업"
    [전용 VM 준비와 일반화 전 점검](../02-4.md#seal)을 먼저 확인합니다. 일반화로 계정과 키가 초기화되므로 업무 VM에서 실행하지 않습니다. 캡처할 VM은 종료 후 자동으로 다시 시작하지 않도록 설정합니다.

### 1. 원본과 제작 VM 준비

1. Ubuntu Cloud Images의 jammy-server-cloudimg-amd64.img (QCOW2) 중 22.04 LTS에 맞는 원본과 서명된 체크섬을 받아 검증합니다. **이미지 → 템플릿 → 로컬에서 템플릿 업로드**에서 KVM, x86_64, QCOW2, 해당 OS, 비공개, SSH 키 사용을 선택합니다.
2. **컴퓨트 → 가상머신 → 가상머신 추가**에서 원본을 선택합니다. 기본 SCSI, UEFI Secure, 패키지 저장소에 접근할 수 있는 망과 임시 키 쌍을 지정합니다. 사용자 데이터에 [배포 절차](#deploy)의 콘솔 암호 설정을 적용합니다. 제작 VM 전용 암호를 사용합니다.
3. **콘솔 보기**에서 ubuntu 계정으로 로그인하고 sudo -i를 실행합니다. cloud-init status --wait가 완료되면 lsblk -f와 findmnt /로 루트 뒤에 확장을 막는 파티션이 없는지 확인합니다. OS 업데이트로 커널이 바뀌면 재부팅한 후 진행합니다.
4. **이미지 → ISO**에 호스트 시각 동기화가 포함된 해당 OS 통합 ABLESTACK Tools ISO를 등록합니다. VM 상세의 **ISO 연결**에서 선택합니다. lsblk로 Tools 레이블을 확인합니다. 아래 /dev/sr0는 실제 Tools 장치로 바꾸고 ConfigDrive는 유지합니다.

### 2. 필수 패키지와 Tools 설치

관리자 셸에서 apt-get update와 apt-get dist-upgrade를 실행하고 새 커널로 재부팅합니다. 이후 apt-get install wireless-regdb "linux-modules-extra-$(uname -r)"를 실행합니다. dpkg --audit에 미구성 패키지가 남지 않아야 합니다.


```bash
apt-get update && apt-get install -y chrony cloud-init cloud-guest-utils e2fsprogs wget mokutil
apt-get install -y "linux-modules-extra-$(uname -r)"
modprobe ptp_kvm
cat /sys/class/ptp/ptp*/clock_name
mkdir -p /mnt/tools
mount -o ro /dev/sr0 /mnt/tools
test -s /mnt/tools/host-clock.sh && bash /mnt/tools/install-linux.sh
```


KVM virtual PTP가 없거나 설치가 실패하면 중단합니다. 커널과 동일한 버전의 서명된 모듈을 설치합니다. 커널 업데이트 후에도 다시 확인합니다. chrony 외의 시각 서비스가 활성 상태라면 충돌을 해소한 뒤 진행합니다.

일반 설치 후 아래 두 설정 파일을 제작 VM에만 작성합니다. 기존 사용자 정의 설정이 있으면 백업한 뒤 충돌 여부를 확인하세요.


```bash
p=/usr/local/lib/python3.10/dist-packages/ablestack_cloud
mkdir -p "$p"
touch "$p/__init__.py"
install -m 644 /mnt/tools/golden/DataSourceCloudStack.py "$p/"
python3 -c 'from ablestack_cloud.DataSourceCloudStack import DataSourceCloudStack'
printf 'policy: enabled\n' >/etc/cloud/ds-identify.cfg
cat >/etc/cloud/cloud.cfg.d/99-ablestack-golden.cfg <<'CFG'
datasource_list: [ ConfigDrive, NoCloud, CloudStack, None ]
datasource_pkg_list: [ ablestack_cloud ]
preserve_hostname: false
disable_root: true
ssh_pwauth: false
ssh_deletekeys: true
allow_public_ssh_keys: true
growpart:
  mode: auto
  devices: ['/']
resize_rootfs: true
datasource:
  CloudStack:
    max_wait: 35
    timeout: 5
CFG
```


### 3. 시각 동기화와 일반화

chrony는 현재 KVM 호스트의 가상 시계만 읽어야 합니다. 100ms를 초과하면 시각이 뒤로 조정될 수도 있습니다. 재부팅 후 아래 명령에서 QGA 활성, KVM 행 앞의 #*, Leap status Normal을 확인합니다. 확인되지 않으면 캡처하지 않습니다.


```bash
systemctl is-active qemu-guest-agent
chronyc sources -n
chronyc tracking
cloud-init schema --system
```


Mold에서 Tools ISO를 분리하기 전에 마운트되어 있으면 umount /mnt/tools를 실행합니다. 제작용 암호와 임시 키를 지우는 아래 명령은 **폐기 가능한 제작 VM에서만** 마지막 콘솔 세션으로 실행합니다. 불필요한 계정, 네트워크 고정값, 셸 기록과 별도 인증 파일도 먼저 제거합니다.


```bash
passwd -l ubuntu
rm -f /home/ubuntu/.ssh/authorized_keys /root/.ssh/authorized_keys /etc/ssh/ssh_host_*key*
cloud-init clean --logs --machine-id --seed
history -c
sync
poweroff
```


### 4. Mold에서 캡처하고 보관하기

1. 종료한 제작 VM을 다시 켜지 말고 **스토리지 → 볼륨 → 해당 ROOT → 템플릿 생성**을 엽니다. 이름에 OS·버전·아키텍처·날짜·리비전을 넣습니다. KVM 매핑과 SSH 키 사용을 확인하고 비공개로 만듭니다. 다운로드 권한은 제작자에게만 허용합니다.
2. **이미지 → 템플릿 → 생성한 이름**에서 준비 완료 후 다운로드합니다. VM에 연결된 차등 디스크 대신 독립 QCOW2를 보관합니다. PowerShell에서 Get-FileHash -Algorithm SHA256 파일경로 로 해시를 계산하고 같은 이름의 .sha256 파일에 기록합니다.
3. [배포 절차](#deploy)대로 다운로드본을 다시 비공개 등록합니다. 서로 다른 키로 새 VM 두 대를 만들어 최초 로그인, SSH 중단 시 콘솔, 사용자 데이터, 프로세스 관리, Secure Boot, SCSI ROOT 확장과 재부팅 후 데이터 유지를 확인합니다. 일반망과 격리 L2 ConfigDrive를 모두 사용합니다.
4. 폐기 가능한 복제본에서 같은 호스트와 QEMU 프로세스를 유지하고 외부 NTP 없이 게스트 시각에 양방향 오차를 차례로 줍니다. 매번 자동 회복과 이후 안정 상태를 확인합니다. 호스트 시각은 바꾸지 않습니다. 결과는 해당 리비전의 검증 기록에 남깁니다.
5. 모든 조건을 충족한 파일만 조직의 이미지 보관소 → OS → 버전 → x86_64에 [제작 절차](#build), [배포 절차](#deploy), SHA-256과 함께 보관합니다. 새 다운로드본의 재사용이 확인된 뒤 이전 리비전을 정리합니다.

## 배포 및 최초 접속 { #deploy }

**첫 로그인 계정은 `ubuntu`입니다.** VM을 만들 때 선택한 SSH 공개 키와 짝을 이루는 개인 키로 접속합니다. **SSH 장애에 대비해 3단계에서 콘솔 암호도 설정하세요.** 공용 초기 비밀번호는 없습니다. 처음부터 root로 로그인하지 마세요.

이미 같은 템플릿이 Mold에 등록되어 있으면 2단계부터 시작하세요.

### 1. Mold에 템플릿 등록

1. Mold에 로그인한 뒤 VM을 만들 계정 또는 프로젝트를 선택합니다.
2. 왼쪽 **이미지 → 템플릿**에서 **로컬에서 템플릿 업로드**를 누릅니다.
3. 파일 선택 창에서 배포용 파일을 보관한 폴더의 **ABLESTACK-UbuntuServer-22.04-LTS-amd64-20261225-r1.qcow2** 파일을 고릅니다. .sha256은 업로드하지 않습니다. 로컬 업로드 버튼이 보이지 않으면 **URL로 템플릿 등록**에서 Mold가 읽을 수 있는 임시 URL을 입력합니다.
4. 아래 표대로 입력하고 **확인**을 누릅니다.

#### 업로드 전 PC에서 파일 손상 확인

이 폴더에서 PowerShell을 열어 실행합니다. False가 나오면 업로드하지 말고 원본을 다시 확보하세요.


```powershell
$file = '.\ABLESTACK-UbuntuServer-22.04-LTS-amd64-20261225-r1.qcow2'
(Get-FileHash -Algorithm SHA256 $file).Hash -eq ((Get-Content "$file.sha256" -First 1) -split '\s+')[0]
```


| 항목 | 선택값 |
|---|---|
| 이름 | Ubuntu Server 22.04 LTS |
| 존 | VM을 배포할 존 |
| 하이퍼바이저 / CPU 아키텍처 / 형식 | KVM / x86_64 / QCOW2 |
| 운영체제 유형 | Ubuntu 22.04 LTS |
| 비밀번호 관리 사용 | 체크 해제 |
| 공개 | 끄기 |

해당 OS가 없으면 관리자에게 OS 유형과 KVM 매핑 등록을 요청하세요. **이미지 → 템플릿**에서 새 항목을 열고 대상 존의 상태가 **다운로드 완료(Download Complete)** 로 바뀌면 사용할 수 있습니다. 임시 URL을 사용했다면 이제 접근을 닫으세요.

### 2. 첫 로그인용 키 준비

1. **컴퓨트 → SSH 키 쌍 → SSH 키 쌍 생성**을 엽니다. 이미 사용할 개인 키와 등록된 키 쌍이 있다면 이름을 확인한 뒤 3단계로 이동합니다.
2. 이름에 `mold-ubuntu24`를 입력합니다. **공개 키** 칸은 비우고 **확인**을 누릅니다.
3. 결과 창에서 **다운로드**를 눌러 `mold-ubuntu24.key`를 안전하게 저장한 뒤 **닫기**를 누릅니다. 개인 키는 이때만 받을 수 있습니다. 다른 사람에게 공유하지 마세요.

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
    - name: ubuntu
      password: 'HASH_HERE'
      type: hash
```


이 설정은 로컬 콘솔에서만 암호 로그인을 허용하며 SSH에는 키를 사용합니다. 사용자 데이터 열람 권한을 제한하고 해시를 다른 VM과 공유하지 마세요.

### 4. VM 생성

1. **컴퓨트 → 가상머신 → 가상머신 추가**를 누릅니다. 존을 고르고 **템플릿**에서 등록한 이름을 검색해 선택합니다. 서비스 오퍼링을 고릅니다.
2. 루트 디스크는 기본 SCSI를 유지합니다. **확장 모드 → 부팅 유형 → UEFI**, **부팅 모드 → Secure**를 선택하세요.
3. 처음에는 DHCP와 Mold 메타데이터를 제공하는 네트워크를 사용하세요. 접속 PC에서 VM까지 통신 경로와 TCP 22 접근을 허용합니다. L2 ConfigDrive만 사용하는 망에서는 별도로 IP 주소와 경로를 준비해야 합니다.
4. **SSH 키 쌍**에 앞서 등록한 키를 반드시 선택합니다.
5. **확장 모드 → 사용자 데이터 → 수동 User Data 입력**을 열어 3단계의 YAML을 그대로 붙여 넣습니다. Base64로 변환하지 마세요. 기존 cloud-config가 있으면 같은 문서에 병합하세요. 첫 부팅 때 메타데이터 또는 ConfigDrive로 이 설정이 전달되어야 합니다.

6. VM 이름을 입력하고 **가상머신 시작**을 켠 채 **VM 시작**을 누릅니다. 목록에서 실행 중으로 바뀌면 VM 이름을 클릭합니다.

### 5. Mold 콘솔에서 처음 로그인하기

1. **컴퓨트 → 가상머신 → VM 이름**에서 **콘솔 보기**를 열고 첫 부팅 초기화가 끝난 뒤 Enter를 누릅니다. DHCP가 없는 L2 ConfigDrive 망에서는 네트워크 대기 때문에 2분 이상 걸릴 수 있습니다. 게스트 IP나 SSH 연결은 필요하지 않습니다.
2. `login:`에 **ubuntu**를 입력합니다. `Password:`에는 3단계에서 정한 **원래 암호**를 입력합니다. 입력한 문자는 화면에 나타나지 않습니다. 해시와 개인 키 암호는 로그인에 사용하지 않습니다.
3. 아래 명령으로 계정과 관리자 권한을 확인하고 IP와 SSH 서비스 상태를 점검합니다.


```bash
whoami
sudo -n id
ip -br addr
sudo systemctl status ssh.socket ssh.service --no-pager
```


Ubuntu에서는 SSH 접속 전까지 ssh.service가 inactive로 보일 수 있습니다. ssh.socket이 active (listening)인지도 확인하세요. 네트워크나 SSH가 끊긴 경우 콘솔에서 IP와 경로를 먼저 점검하고, 필요하면 `sudo systemctl start ssh.socket`으로 SSH 수신을 시작합니다.

관리자 작업은 `sudo -i`로 시작합니다. 완료하면 `exit`로 관리자 셸을 종료하고 다시 `exit`로 로그아웃합니다. 콘솔 창만 닫으면 로그인 세션이 남을 수 있습니다.

**이미 만든 VM에서 콘솔 암호를 설정하지 않은 경우** SSH가 가능할 때 `sudo passwd ubuntu`로 암호를 설정하고 콘솔 로그인을 확인한 뒤 SSH를 종료하세요. 첫 부팅 이후 사용자 데이터 변경만으로는 암호가 적용되지 않습니다. 두 접속 수단이 모두 막혔다면 관리자와 복구 매체 또는 디스크 복구 절차를 진행해야 합니다.

### DHCP 없는 L2에서 고정 주소 설정

**컴퓨트 → 가상머신 → 가상머신 추가**에서 ConfigDrive를 제공하는 L2 네트워크를 선택하고 위 사용자 데이터와 키를 지정합니다. DHCP를 기다리는 동안 콘솔 로그인이 약 2분 이상 늦어질 수 있습니다. 로그인 후 `ip -br link`로 장치 이름을 확인합니다. 아래 `enp3s0`와 `192.0.2.20/24`는 실제 장치와 할당받은 미사용 주소로 바꿉니다. 외부 통신이 필요하면 네트워크 관리자가 지정한 기본 경로와 DNS를 별도로 설정하세요.

다른 네트워크 설정과 충돌하지 않는지 확인한 뒤 콘솔에서 다음을 실행합니다.


```bash
sudo tee /etc/netplan/90-local-static.yaml >/dev/null <<'YAML'
network:
  version: 2
  ethernets:
    enp3s0:
      dhcp4: false
      addresses: [192.0.2.20/24]
YAML
sudo chmod 600 /etc/netplan/90-local-static.yaml
sudo netplan try
ip -br address
```


주소가 적용되면 제한 시간 안에 Enter로 확정합니다.

### 6. SSH로 처음 로그인하기

Mold의 **컴퓨트 → 가상머신 → VM 이름 → NIC** 탭을 열어 접속 가능한 IP를 확인합니다. 사설망이면 VPN 등으로 해당 망에 먼저 연결하세요. 첫 부팅 초기화가 끝날 때까지 잠시 기다린 뒤 PowerShell에서 실행합니다.


```powershell
$key = "$HOME\Downloads\mold-ubuntu24.key"
$ip = Read-Host 'VM IP 주소'
ssh -o IdentitiesOnly=yes -i $key "ubuntu@$ip"
```


다운로드 폴더가 다르거나 기존 키를 썼다면 $key에 실제 개인 키 경로를 넣습니다. 첫 연결 시 호스트 키 지문을 관리자가 확인한 값과 대조한 뒤 yes를 입력합니다. passphrase를 묻는 경우 키 생성 때 정한 암호를 입력합니다.

접속 후 아래 명령을 실행해 사용자 이름이 `ubuntu`인지 확인하고, 관리자 작업이 필요할 때만 sudo를 사용합니다.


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
4. 설정 복구가 필요할 때만 VM의 **ISO 연결**에서 ABLESTACK-Tools-ubuntu-process-314-2f3ddfb.iso을 선택합니다. 콘솔에서 `lsblk -f`로 Tools 장치를 찾아 `sudo mkdir -p /mnt/tools`, `sudo mount -o ro /dev/sr0 /mnt/tools`, `sudo bash /mnt/tools/host-clock.sh enable-step` 순서로 실행합니다. /dev/sr0는 실제 장치로 바꾸고 ConfigDrive는 유지하세요. 상태를 다시 확인하고 `sudo umount /mnt/tools` 후 **ISO 분리**를 누릅니다.

### 기본 방화벽과 수신 포트

UFW의 기본 상태는 inactive이며 입력 기본 정책은 ACCEPT입니다. 게스트에서 관리용 원본 주소를 제한하지 않으므로 배포 전에 네트워크 접근 범위를 지정하세요.

| 포트 | 서비스 | 수신 범위 | 권장 접근 범위 |
|---|---|---|---|
| TCP 22 | SSH 공개 키 로그인 | IPv4·IPv6 모든 인터페이스 | 관리자 IP 또는 관리망 |


TCP·UDP 53(로컬 DNS)과 UDP 323(chrony)은 루프백에서만 수신합니다. DHCP를 사용하면 클라이언트가 UDP 68 또는 546을 추가로 사용할 수 있습니다. 별도 외부 포트 포워딩은 필요 없습니다.

**Mold → 네트워크 → 대상 네트워크**에서 연결된 보안 그룹, 네트워크 ACL 또는 공인 IP의 방화벽 규칙을 확인합니다. 네트워크 유형에 따라 외부 방화벽에서 제어할 수도 있습니다. SSH만 필요하면 관리자 주소에서 오는 TCP 22만 허용하세요. **컴퓨트 → 가상머신 → VM 이름 → 콘솔 보기**와 QEMU 게스트 에이전트를 위해 VM에 포트를 추가로 열 필요는 없습니다. 설치 후 콘솔에서 **sudo ss -lntup**으로 현재 수신 상태를 확인할 수 있습니다.

### 나중에 루트 디스크 늘리기

데이터를 백업한 뒤 Mold의 **스토리지 → 볼륨**에서 VM 이름과 ROOT 유형을 대조합니다. 해당 볼륨의 **볼륨 크기 변경**을 눌러 더 큰 용량을 지정하고 **확인**을 누릅니다. 작업 완료 후 **컴퓨트 → 가상머신 → VM 이름**에서 재부팅합니다. 다시 로그인해 `lsblk`와 `df -h /`로 늘어난 공간을 확인하세요. 루트 파티션 뒤에 새 파티션을 만들면 확장이 막힐 수 있습니다.

### Mold에서 프로세스 확인

**컴퓨트 → 가상머신 → 대상 VM → 프로세스**에서 목록을 새로 고칩니다. 목록이 비어 있으면 콘솔에서 ABLESTACK Tools와 게스트 에이전트가 실행 중인지 확인하세요. 조회된 항목 중 관리 대상으로 등록하고 승인한 프로세스만 제어합니다. 재시작이나 종료 전에는 대상과 서비스 영향을 확인하세요.

## 배포 결과 검증 { #verify }

**검증 범위** — 등록한 QCOW2에서 VM을 배포하고 `ubuntu` 계정의 키 로그인을 확인했습니다. 게스트에서 Ubuntu 22.04.5 LTS, cloud-init 완료, QEMU 게스트 에이전트 활성, KVM 시간원 선택과 Secure Boot 활성 상태를 확인했습니다. 프로세스 조회에서 135개 항목을 반환했습니다. 수량은 시험 시점의 값이며 목록 조회와 프로세스 제어는 별도로 검사합니다.

이 문서의 제작 절차는 해당 이미지의 제작 기록을 기준으로 정리했습니다. 위 결과는 보관한 파일의 무결성을 확인하고 Mold에서 재현한 범위입니다. 설치 원본부터의 신규 제작과 모든 인수 시험을 완료했다는 의미는 아닙니다.

### 등록 상태 확인

Mold에서 등록한 템플릿의 OS 유형과 준비 상태를 파일의 제작 기록과 대조합니다.


![Ubuntu Server 22.04 LTS 템플릿의 KVM 매핑과 준비 상태](../../assets/images/practice/golden/t34.png){ .gui-screen loading=lazy }


### 배포 설정과 결과 확인

가상머신 상세 화면에서 템플릿과 OS 유형을 확인합니다. 펌웨어와 게스트 장치가 제작 기준과 다른 경우에는 입력값과 호스트 지원 범위를 먼저 점검합니다.


![Ubuntu Server 22.04 LTS 배포 대상 템플릿과 OS 유형](../../assets/images/practice/golden/vm34.png){ .gui-screen loading=lazy }


![Ubuntu Server 22.04 LTS 가상머신의 CPU 아키텍처와 부팅 옵션](../../assets/images/practice/golden/mode34.png){ .gui-screen loading=lazy }


![Ubuntu Server 22.04 LTS 최초 배포 VM의 Mold 상태](../../assets/images/practice/golden/state34.png){ .gui-screen loading=lazy }


![배포한 VM의 게스트 콘솔과 최초 로그인 화면](../../assets/images/practice/golden/boot34.png){ .gui-screen loading=lazy }


![Mold의 프로세스 탭에서 목록을 조회한 결과](../../assets/images/practice/golden/proc34.png){ .gui-screen loading=lazy }


### 운영 승인 전 확인

[공통 검증표](../02-4.md#acceptance)에 따라 콘솔 로그인과 네트워크를 나누어 확인합니다. 사용권이 허용하는 별도 VM에서 키와 시스템 식별자의 독립성, 시간 동기화, 게스트 도구, 디스크 확장과 재부팅 후 데이터 보존 여부를 확인합니다. 지원하지 않는 항목은 사유와 함께 기록합니다.

[골든 이미지 관리로 돌아가기](../02-4.md) · [Mold 템플릿 관리](../../admin-guide/mold/mold-admin-guide-image-template.md)
