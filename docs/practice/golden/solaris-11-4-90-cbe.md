# Solaris 11.4.90 CBE 골든 이미지 { .gui-guide }

버전에 맞는 가상 장치와 부팅 방식을 먼저 확인합니다. VM에서 네트워크 설정과 시간 동기화를 확인한 뒤 배포 여부를 결정합니다. 이미 승인된 QCOW2를 받았다면 [배포 및 최초 접속](#deploy)으로 이동합니다.

!!! warning "이미지 사용 범위"
    이 예시는 비공개 시험용입니다. 원본 사용권에서 허용한 환경과 기간, 실행 수량을 확인한 뒤 제작합니다. 구독 정보와 제품 키를 이미지에 포함하지 않습니다.

[Europa 게스트 호환성에서 장치와 Mold 기능 확인하기](../../releaseNote/guest-compatibility.md#unix)

## 시작 전 확인

Mold에서 **Solaris 11.4.90 CBE (64-bit)** 유형을 선택할 수 있는지 확인합니다. 해당 항목이 없으면 [공통 준비 절차](../02-4.md#compatibility)에 따라 OS 목록과 KVM 매핑을 확인합니다. 이름이 비슷한 다른 유형으로 대체하면 펌웨어나 장치 구성이 달라질 수 있습니다.

아래 값은 이 예시 리비전의 식별 정보입니다. 직접 제작한 파일은 별도로 해시를 계산하고 전용 기록을 보관합니다.

| 확인 대상 | 기준값 |
| --- | --- |
| 설치 매체 예시 | `sol-11_4_90_212_0-text-x86.iso` |
| 설치 매체 SHA-256 | `93b2f9d9d33e04afe4905662aa344d9a4a14fa62959eca2ff35f0e48a4a58f3c` |
| QCOW2 파일 | `ABLESTACK-Solaris-11.4.90-CBE-x86-64-r2.qcow2` |
| QCOW2 SHA-256 | `5a50789c07ce499ab114ec6f0fa02a78c433355dc9daa86da26a68ada631aa58` |
| ABLESTACK Tools 제작 ISO | `ABLESTACK-Tools-solaris-process-351-d149c99.iso` |
| Tools ISO SHA-256 | `86176e953a8a03a83b93167e6c1c5c761494e57491651d8d856cbe9bc3610b5f` |

Mold **이미지 → ISO**에서 위 매체를 먼저 확인합니다. [Tools v0.11.1 배포 파일](https://github.com/ablecloud-team/ablestack-qemu-exec-tools/releases/tag/v0.11.1)은 같은 버전에서도 교체될 수 있습니다. 기록한 빌드가 없으면 동일한 해시의 보관본을 찾습니다. 새 빌드로 바꿀 때는 해당 릴리즈의 `SHA256SUMS`와 호스트 패키지 호환성을 확인하고 새 리비전으로 시험합니다.

## 제작 절차 { #build }

!!! warning "제작 VM 전용 작업"
    [전용 VM 준비와 일반화 전 점검](../02-4.md#seal)을 먼저 확인합니다. 일반화로 계정과 키가 초기화되므로 업무 VM에서 실행하지 않습니다. 캡처할 VM은 종료 후 자동으로 다시 시작하지 않도록 설정합니다.

### 1. 준비

- Oracle Technology Network Developer License Terms를 확인합니다. 개발·시험용 비공개 환경에서만 작업하고 설치 대수와 백업 수를 관리합니다. 설치 원본, 템플릿 및 내보낸 파일을 공개하지 않습니다.
- Oracle Solaris 다운로드 페이지에서 CBE x86 Text ISO를 받아 공식 ZIP의 SHA-256을 대조하고 압축을 풉니다. 이 버전의 파일은 sol-11_4_90_212_0-text-x86.iso입니다.
- Mold **이미지 → ISO**에서 원본을 비공개 부팅 가능 ISO로 등록합니다. OS는 Solaris 11.4.90 CBE (64-bit)입니다. 별도로 OS 공통 ABLESTACK Tools의 Solaris ISO가 등록돼 있어야 합니다.

### 2. 설치

1. Mold **컴퓨트 → 가상머신 → 가상머신 추가**에서 ISO 설치를 선택합니다. 2 vCPU, 6 GiB 메모리, 32 GiB SCSI 루트 디스크와 외부에 공개되지 않은 DHCP 작업망을 사용합니다. UEFI Legacy를 지정합니다. Q35, ABLECLOUD CO.LTD / ABLESTACK CELL Hypervisor SMBIOS, VirtIO Net Modern 전용, COM1 콘솔과 COM2 에이전트를 지원하는 Mold를 사용합니다.
2. 콘솔에서 Text Installer를 열어 US-English 키보드, English, Local Disks, 빈 작업 디스크 전체, UTC, DHCP net0를 선택합니다. 작업용 root 암호만 설정하고 별도 사용자 생성은 건너뜁니다. 설치를 완료하고 원본을 분리한 후 디스크로 부팅합니다.
3. **ISO 연결**에서 Solaris Tools를 선택합니다. 콘솔에서 root로 로그인하고 `iostat -En`과 `ls /dev/dsk/*p0`로 DVD 장치를 찾습니다. 아래 c1t0d0p0를 실제 DVD 장치로 바꿉니다.


```sh
mkdir -p /mnt/tools
mount -F hsfs -o ro /dev/dsk/c1t0d0p0 /mnt/tools
cd /mnt/tools
/bin/sh ./install-solaris.sh
svcs application/ablestack-agent application/ablestack-init
cd /
umount /mnt/tools
```


두 서비스가 online이면 Mold에서 Tools ISO를 분리합니다. 호스트 시각 보정은 자동 적용됩니다. 별도 외부 NTP 서비스를 활성화하지 않습니다.

### 3. 최초 로그인과 방화벽 준비


```sh
useradd -m -d /export/home/solaris -s /usr/bin/bash solaris
echo 'solaris ALL=(ALL) ALL' > /etc/sudoers.d/solaris
chmod 440 /etc/sudoers.d/solaris
visudo -c
svcadm disable -s system/webui/server
printf 'PasswordAuthentication no\nKbdInteractiveAuthentication no\n' > /etc/ssh/sshd_config.d/10-ablestack.conf
/usr/lib/ssh/sshd -t
pfctl -nf /etc/firewall/pf_ssh_only.conf
cat /etc/firewall/pf_ssh_only.conf > /etc/firewall/pf.conf
svcadm enable -s network/firewall
eeprom console=text
bootadm set-menu timeout=0
```


### 4. 일반화 및 저장

다음 명령은 새로 만든 전용 제작 VM에서만 실행합니다. 로그인 암호와 호스트 키가 삭제됩니다. 먼저 `zfs list -t snapshot`에서 초기 설치 스냅숏을 확인하고 준비 중에 생성된 @install 스냅숏에만 `zfs destroy 데이터셋@install`을 실행합니다. 작업 암호가 담긴 이전 스냅숏이나 개인 키·사용자 데이터를 포함하지 않습니다.


```sh
unset HISTFILE
history -c
svcadm disable -st ssh
ipadm delete-addr -r net0/v4
passwd -N root
passwd -N solaris
rm -f /etc/ssh/ssh_host_{ecdsa,ed25519,rsa}_key{,.pub} /etc/hostid /root/.bash_history
touch /var/db/ablestack-firstboot
chmod 600 /var/db/ablestack-firstboot
bootadm update-archive && sync && halt
```


종료가 끝나면 다시 부팅하지 않습니다. Mold에서 제작 VM이 중지된 것을 확인한 후 **스토리지 → 볼륨 → ROOT 볼륨 → 템플릿 생성**을 선택합니다. SSH 키 사용과 다운로드를 허용하고 비밀번호 관리와 공개를 끕니다. 별도 VM의 최초 사용 절차는 [배포 절차](#deploy)를 따릅니다. 사용권 범위 안에서 합격본만 비공개 보관하고 다운로드한 QCOW2의 SHA-256을 함께 기록합니다.

## 배포 및 최초 접속 { #deploy }

Oracle Solaris 개발·시험 전용입니다. 사용권이 허용하는 범위에서 비공개로 사용하고 제3자 공유 및 운영 배포를 금지합니다.
로그인 계정은 `solaris`입니다. 콘솔에는 아래에서 정한 암호를, SSH에는 VM별 개인 키를 사용합니다. 공통 암호는 없습니다. 첫 부팅 때 콘솔 암호를 빠뜨리면 SSH 장애 시 로그인할 수 없습니다. 이미 등록한 템플릿이라면 2단계부터 시작합니다.

### 1. Mold에 템플릿 등록

1. 이 폴더에서 PowerShell을 열어 파일이 온전한지 확인합니다. 결과가 True일 때만 진행합니다.


```powershell
$f = '.\ABLESTACK-Solaris-11.4.90-CBE-x86-64-r2.qcow2'
(Get-FileHash $f -Algorithm SHA256).Hash -eq ((Get-Content "$f.sha256" -First 1) -split '\s+')[0]
```


2. Mold의 **이미지 → 템플릿 → 로컬에서 템플릿 업로드**에서 QCOW2 파일을 선택합니다. 로컬 업로드가 없으면 관리 서버가 접근할 수 있는 임시 다운로드 주소를 준비하고 **URL로 템플릿 등록**을 사용합니다.
3. 존을 선택하고 KVM, x86_64, QCOW2, **Solaris 11.4.90 CBE (64-bit)**를 지정합니다. SSH 키 사용을 켜고 비밀번호 관리, 공개, 추천은 끕니다. 해당 OS와 COM2 게스트 서비스를 지원하는 Mold가 필요합니다.
4. 등록한 존에서 Ready가 표시될 때까지 기다립니다.

### 2. 최초 로그인 준비

1. **컴퓨트 → SSH 키 쌍**에서 개인 키를 보유한 공개 키를 등록하거나 키 쌍을 만들고 개인 키를 안전한 곳에 저장합니다.

2. 콘솔 전용 암호를 VM별로 다르게 정합니다. 신뢰할 수 있는 PC에서 아래 명령을 실행해 암호를 두 번 입력하고 출력된 `$6$` 해시 전체를 복사합니다. 개인 키와 암호 원문은 Mold에 입력하지 않습니다.


```sh
openssl passwd -6
```


3. **컴퓨트 → 사용자 데이터**에 다음 내용을 등록하세요. HASH_HERE는 복사한 해시 전체로 교체합니다. 작은따옴표를 유지하고 첫 줄 앞에 공백을 넣지 않습니다. 이 템플릿은 SMF의 ablestack-init 서비스로 셸 사용자 데이터를 처리합니다. COM2에 연결된 ablestack-agent가 Mold의 게스트 명령을 처리하므로 다른 에이전트를 같은 포트에 연결하지 마세요. YAML 형식의 cloud-config는 지원하지 않습니다.


```sh
#!/bin/sh
set -eu
/usr/bin/passwd -p 'HASH_HERE' solaris
```


### 3. 가상머신 생성

1. **컴퓨트 → 가상머신 → 가상머신 추가**에서 존과 이 템플릿을 고릅니다. CPU 2개 이상, 메모리 4 GiB 이상, SCSI 루트 디스크 32 GiB 이상을 사용합니다.
2. **UEFI → Legacy**를 선택하고 Secure Boot를 끕니다. Solaris 전용 OS 유형을 사용하면 Mold가 Q35와 VirtIO Net Modern 전용 장치를 구성합니다. 현재 KVM 호스트 시각에 맞추는 주기적 보정은 필수이며 자동 적용됩니다. COM2와 ablestack-agent를 유지하고 외부 NTP를 함께 켜지 마세요.
3. 신뢰할 수 있는 DHCP 및 메타데이터 제공 네트워크나 ConfigDrive를 제공하는 격리 L2를 선택합니다. DHCP가 없는 L2에서는 사용자 데이터 끝에 다음 줄을 추가하되 예시 주소를 해당 망의 미사용 주소로 변경합니다.


```sh
/usr/sbin/ipadm delete-addr net0/v4 || :
/usr/sbin/ipadm create-addr -T static -a 192.0.2.91/24 net0/static
```


4. 위에서 만든 SSH 키 쌍과 사용자 데이터를 **둘 다 선택한 후** 생성합니다. 사용자 데이터는 최초 한 번 root 권한으로 실행되므로 신뢰할 수 있는 내용만 지정하십시오.

### 4. 최초 로그인과 운영

- **컴퓨트 → 가상머신 → 대상 VM → 콘솔 보기**를 열고 사용자 이름 solaris와 2단계에서 정한 원래 암호로 로그인합니다. 해시 문자열을 입력하지 않습니다. 기기 변경 알림이 로그인 안내를 덮으면 Enter를 눌러 새 프롬프트를 표시합니다. 관리자 작업은 `sudo -i`를 실행하고 같은 암호를 입력합니다.
- **NIC**에서 IP를 확인합니다. 콘솔에서는 `ipadm`을 사용합니다. SSH는 `ssh -i 개인키경로 solaris@VM주소`로 접속합니다. SSH 암호 및 root 직접 로그인은 차단됩니다.
- 암호가 설정되지 않으면 먼저 사용자 데이터와 제공 방식을 확인합니다. 전용 사용자 데이터가 빠진 새 VM은 올바른 설정으로 다시 생성하세요. 기존 데이터가 있다면 먼저 보존하세요.
- 방화벽은 Solaris PF의 SSH 전용 정책입니다. 외부에서 신규로 연결할 수 있는 TCP 포트는 22입니다. DHCP 응답 UDP 67→68, DHCPv6 응답 547→546과 필수 IPv6 ICMP 유형 2·134·135·136을 허용합니다. Mold 네트워크의 접근 규칙도 별도로 적용됩니다.
- 루트 볼륨 증설은 VM을 종료하고 Mold **스토리지 → 볼륨 → 해당 ROOT 볼륨 → 크기 변경**에서 늘린 후 부팅합니다. 콘솔에서 `zpool list rpool`과 `df -h /`로 증가한 용량을 확인합니다.

### Mold에서 프로세스 확인

**컴퓨트 → 가상머신 → 대상 VM → 프로세스**에서 목록을 새로 고칩니다. 목록이 비어 있으면 콘솔에서 ABLESTACK Tools와 게스트 에이전트가 실행 중인지 확인하세요. 조회된 항목 중 관리 대상으로 등록하고 승인한 프로세스만 제어합니다. 재시작이나 종료 전에는 대상과 서비스 영향을 확인하세요.

최초 초기화는 OS 전용 ABLESTACK Tools가 처리합니다. Linux용 cloud-init 설정을 그대로 사용하지 마세요.

## 배포 결과 검증 { #verify }

**검증 범위** — KVM 에이전트의 게스트별 가상 장치 구성을 갱신한 뒤 새 VM을 배포해 Mold에서 실행 중 상태를 확인했습니다. ConfigDrive에 VM별 초기 설정을 전달하고 콘솔에서 로그인과 커널 버전, 루트 파일시스템을 확인했습니다. Mold에서 프로세스 목록을 확인하지 못했습니다. 게스트 도구와 해당 OS에 대한 호스트 지원 범위를 확인한 후 재검증해야 합니다.

이 문서의 제작 절차는 해당 이미지의 제작 기록을 기준으로 정리했습니다. 위 결과는 보관한 파일의 무결성을 확인하고 Mold에서 재현한 범위입니다. 설치 원본부터의 신규 제작과 모든 인수 시험을 완료했다는 의미는 아닙니다.

### 등록 상태 확인

Mold에서 등록한 템플릿의 OS 유형과 준비 상태를 파일의 제작 기록과 대조합니다.


![Solaris 11.4.90 CBE 템플릿의 KVM 매핑과 준비 상태](../../assets/images/practice/golden/t33.png){ .gui-screen loading=lazy }


### 배포 설정과 결과 확인

가상머신 상세 화면에서 템플릿과 OS 유형을 확인합니다. 펌웨어와 게스트 장치가 제작 기준과 다른 경우에는 입력값과 호스트 지원 범위를 먼저 점검합니다.


![Solaris 11.4.90 CBE 배포 대상 템플릿과 OS 유형](../../assets/images/practice/golden/vm33.png){ .gui-screen loading=lazy }


![Solaris 11.4.90 CBE 가상머신의 CPU 아키텍처와 부팅 옵션](../../assets/images/practice/golden/mode33.png){ .gui-screen loading=lazy }


![Solaris 11.4.90 CBE 최초 배포 VM의 Mold 상태](../../assets/images/practice/golden/state33.png){ .gui-screen loading=lazy }


![Solaris 11.4.90 CBE 에이전트 갱신 후 재배포 상태](../../assets/images/practice/golden/retry33.png){ .gui-screen loading=lazy }


![콘솔에서 로그인 계정과 커널 버전, 루트 파일시스템을 확인한 결과](../../assets/images/practice/golden/verified33.png){ .gui-screen loading=lazy }


### 운영 승인 전 확인

[공통 검증표](../02-4.md#acceptance)에 따라 콘솔 로그인과 네트워크를 나누어 확인합니다. 사용권이 허용하는 별도 VM에서 키와 시스템 식별자의 독립성, 시간 동기화, 게스트 도구, 디스크 확장과 재부팅 후 데이터 보존 여부를 확인합니다. 지원하지 않는 항목은 사유와 함께 기록합니다.

[골든 이미지 관리로 돌아가기](../02-4.md) · [Mold 템플릿 관리](../../admin-guide/mold/mold-admin-guide-image-template.md)
