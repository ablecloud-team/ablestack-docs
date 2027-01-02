# OpenBSD 8.0 골든 이미지 { .gui-guide }

설치 대상에 맞는 펌웨어와 디스크 버스를 먼저 확인합니다. 최초 부팅에서 콘솔 계정과 SSH 공개 키가 적용되는지 각각 확인합니다. 이미 승인된 QCOW2를 받았다면 [배포 및 최초 접속](#deploy)으로 이동합니다.

[Europa 게스트 호환성에서 장치와 Mold 기능 확인하기](../../releaseNote/guest-compatibility.md#bsd)

## 시작 전 확인

Mold에서 **OpenBSD 8.0 (64-bit)** 유형을 선택할 수 있는지 확인합니다. 해당 항목이 없으면 [공통 준비 절차](../02-4.md#compatibility)에 따라 OS 목록과 KVM 매핑을 확인합니다. 이름이 비슷한 다른 유형으로 대체하면 펌웨어나 장치 구성이 달라질 수 있습니다.

아래 값은 이 예시 리비전의 식별 정보입니다. 직접 제작한 파일은 별도로 해시를 계산하고 전용 기록을 보관합니다.

| 확인 대상 | 기준값 |
| --- | --- |
| 설치 매체 예시 | `install80.iso` |
| 설치 매체 SHA-256 | `bc85d747c6ee4354d14fbfeee38087500386a2e9d86fa7b5ab13d840d902aa33` |
| QCOW2 파일 | `ABLESTACK-OpenBSD-8.0-x86_64-20261227-r3.qcow2` |
| QCOW2 SHA-256 | `3ddfbca536486ea76b8d9679c9f2e7bdf599f690f02330a61780655f0bc340b2` |
| ABLESTACK Tools 제작 ISO | `ABLESTACK-Tools-openbsd-process-338-6767e1e.iso` |
| Tools ISO SHA-256 | `70bc7580bcfe3b2bc391a7912c5774872c377b3d38fe55b008bee5d4c7fa82a2` |

Mold **이미지 → ISO**에서 위 매체를 먼저 확인합니다. [Tools v0.11.1 배포 파일](https://github.com/ablecloud-team/ablestack-qemu-exec-tools/releases/tag/v0.11.1)은 같은 버전에서도 교체될 수 있습니다. 기록한 빌드가 없으면 동일한 해시의 보관본을 찾습니다. 새 빌드로 바꿀 때는 해당 릴리즈의 `SHA256SUMS`와 호스트 패키지 호환성을 확인하고 새 리비전으로 시험합니다.

## 제작 절차 { #build }

!!! warning "제작 VM 전용 작업"
    [전용 VM 준비와 일반화 전 점검](../02-4.md#seal)을 먼저 확인합니다. 일반화로 계정과 키가 초기화되므로 업무 VM에서 실행하지 않습니다. 캡처할 VM은 종료 후 자동으로 다시 시작하지 않도록 설정합니다.

기존 서버에 적용하지 마세요. 아래 절차에서 제작용 암호, SSH 호스트 키와 로그가 제거됩니다.

### 1. 설치 원본과 Tools 준비

1. [OpenBSD 8.0 공식 릴리즈](https://www.openbsd.org/80.html)에서 amd64용 install80.iso와 SHA256.sig를 받습니다. 해당 릴리즈의 base 공개 키로 서명과 원본을 확인합니다. 이 절차에서 사용하는 ISO의 SHA-256은 bc85d747c6ee4354d14fbfeee38087500386a2e9d86fa7b5ab13d840d902aa33입니다.
2. 위 매체 정보와 일치하는 openbsd 통합 ISO를 준비합니다. Mold **이미지 → ISO**에 없다면 부팅 가능을 끄고 비공개로 등록합니다.
3. Mold **이미지 → ISO**에서 원본은 부팅 가능으로, Tools는 부팅 불가로 등록합니다. 이미 같은 매체가 있다면 기존 항목을 사용합니다.

### 2. 빈 제작 VM 설치

1. **컴퓨트 → 가상머신 → 가상머신 추가**에서 ISO 설치를 선택합니다. KVM, OpenBSD 8.0 (64-bit), UEFI / Legacy, SCSI 루트 10 GiB 이상, VirtIO NIC를 사용합니다. Secure Boot는 끕니다. COM1과 QGA 전용 COM2를 분리하는 Mold 버전이 필요합니다.
2. 콘솔에서 Install을 선택합니다. 임시 호스트 이름과 고유한 root 암호를 정하고 SSH 서버를 사용하되 root의 SSH 로그인은 허용하지 않습니다. 화면 콘솔을 기본으로 두고 시간대는 UTC로 설정합니다. 설치 중 일반 사용자 생성은 건너뜁니다. 이후 Tools 설치기가 openbsd 계정을 만듭니다.
3. 빈 sd0에 GPT를 구성합니다. 자동 레이아웃 편집에서 EFI 파티션을 그대로 보존하고 자동 생성된 swap, /usr 및 /home 등 별도 데이터 영역을 제거해 a 파티션을 남은 끝까지 확장합니다. 저장하기 전에 a의 마운트 지점이 /이고 EFI 영역과 겹치지 않는지 확인합니다. FFS를 사용합니다. 루트 뒤에 다른 영역을 만들지 않습니다.
4. 설치 세트를 CD에서 설치하고 기본 다중 프로세서 커널을 사용합니다. 설치가 끝나면 CD를 분리해 재부팅합니다. 인터넷에 연결된 신뢰할 수 있는 환경에서 fw_update 및 syspatch를 실행하고 필요한 경우 재부팅합니다. 패치 후 커널 및 장치 호환성을 다시 확인합니다.

### 3. Tools 설치 및 일반화

**가상머신 상세 → ISO 연결**에서 OpenBSD 통합 매체를 선택합니다. 콘솔에서 root로 로그인합니다. dmesg로 Tools의 CD 장치 이름을 확인한 후 아래 cd0a를 실제 이름으로 조정합니다. 다른 CD가 먼저 연결되었다면 cd1a일 수 있습니다. 설치기가 ISO의 릴리즈별 패키지에서 qemu-ga, py3-psutil 및 py3-yaml과 의존성을 설치합니다.


```sh
mount -t cd9660 -o ro,nodev,nosuid /dev/cd0a /mnt
ksh /mnt/install-openbsd.sh --golden-image
umount /mnt
rcctl disable smtpd sndiod
```


OpenBSD 부트로더가 QGA의 직렬 메시지를 부팅 명령으로 해석하면 자동 부팅이 멈출 수 있습니다. 아래 일반화 명령에 포함된 /etc/boot.conf 설정을 유지합니다. 복구 시에는 외부 설치 ISO를 먼저 부팅합니다.

Mold에서 ISO를 분리합니다. SSH 암호 인증이 비활성화됐는지 확인하고 기본 방화벽 규칙을 검토합니다. VM을 끄기 직전에 다음 명령을 실행합니다. 이 단계부터 템플릿 추출이 끝날 때까지 다시 부팅하지 않습니다.


```sh
set -eu
export PATH=/sbin:/bin:/usr/sbin:/usr/bin:/usr/local/sbin:/usr/local/bin
test -f /etc/ablestack-firstboot
test -f /usr/local/libexec/ablestack-clock
test -f /etc/hostname.vio0
test "$(uname)" = OpenBSD
rcctl check qemu_ga
rcctl ls on | grep -x ablestack_init
usermod -p '*' root
test ! -s /etc/doas.conf; echo "permit :wheel as root" >/etc/doas.conf; chmod 600 /etc/doas.conf; doas -C /etc/doas.conf
usermod -p '*' openbsd
rm -f /etc/master.passwd.bak /etc/passwd.bak /etc/ssh/ssh_host_* /root/.history /root/.ssh/authorized_keys /root/.ssh/known_hosts /home/openbsd/.ssh/authorized_keys /var/db/dhcpleased/* /etc/hostid /var/run/ablestack-boot-id /var/cron/tabs/root.bak
rm -f /var/backups/master.passwd.* /var/backups/passwd.* /var/db/host.random
rm -f /var/db/ablestack-process-actions/*.json
echo "# DHCP or ConfigDrive" >/etc/resolv.conf
echo localhost >/etc/myname
echo 'inet autoconf' >/etc/hostname.vio0
for f in /var/log/authlog /var/log/messages /var/log/wtmp /var/log/lastlog /var/log/daemon /var/mail/root;do
 if test -f "$f";then : >"$f";fi
done
awk -F: '$1=="root"||$1=="openbsd" {if ($2!="*") exit 1;print $1,"locked"}' /etc/master.passwd
sync
echo boot /bsd >/etc/boot.conf
chmod 644 /etc/boot.conf
sync
echo SEALED
shutdown -p now
```


### 4. 템플릿 저장

1. Mold에서 VM이 정지되면 **스토리지 → 볼륨**에서 해당 루트 볼륨을 선택해 **템플릿 생성**을 실행합니다. OpenBSD 8.0 (64-bit), SSH 키 사용, 비공개, 추출 가능으로 설정하고 비밀번호 관리는 끕니다.
2. **이미지 → 템플릿**에서 Ready가 된 항목의 다운로드를 실행합니다. 파일명을 ABLESTACK-OpenBSD-8.0-x86_64-20261227-r3.qcow2으로 정합니다. qemu-img check와 qemu-img info로 파일 정합성 및 외부 backing file이 없음을 확인합니다. 새로 제작한 파일의 체크섬은 직접 생성합니다.


```sh
sha256sum ABLESTACK-OpenBSD-8.0-x86_64-20261227-r3.qcow2 >ABLESTACK-OpenBSD-8.0-x86_64-20261227-r3.qcow2.sha256
```


3. [배포 절차](#deploy)에 따라 별도 템플릿으로 다시 등록합니다. 서로 다른 SSH 키와 콘솔 암호로 일반망과 ConfigDrive 지원 L2에서 새 VM을 만듭니다. 고유 호스트 키와 최초 로그인, 프로세스 관리, 같은 호스트에서의 지속 시각 보정, 재부팅, 디스크 확장 및 데이터 보존을 확인한 후 사용합니다.

## 배포 및 최초 접속 { #deploy }

로그인 계정은 `openbsd`입니다. 콘솔에는 아래에서 정한 암호를, SSH에는 VM별 개인 키를 사용합니다. 공통 암호는 없습니다. 첫 부팅 때 콘솔 암호를 빠뜨리면 SSH 장애 시 로그인할 수 없습니다. 이미 등록한 템플릿이라면 2단계부터 시작합니다.

### 1. Mold에 템플릿 등록

1. 이 폴더에서 PowerShell을 열어 파일이 온전한지 확인합니다. 결과가 True일 때만 진행합니다.


```powershell
$f = '.\ABLESTACK-OpenBSD-8.0-x86_64-20261227-r3.qcow2'
(Get-FileHash $f -Algorithm SHA256).Hash -eq ((Get-Content "$f.sha256" -First 1) -split '\s+')[0]
```


2. Mold의 **이미지 → 템플릿 → 로컬에서 템플릿 업로드**에서 QCOW2 파일을 선택합니다. 로컬 업로드가 없으면 관리 서버가 접근할 수 있는 임시 다운로드 주소를 준비하고 **URL로 템플릿 등록**을 사용합니다.
3. 존을 선택하고 KVM, x86_64, QCOW2, **OpenBSD 8.0 (64-bit)**를 지정합니다. SSH 키 사용을 켜고 비밀번호 관리, 공개, 추천은 끕니다. 해당 OS와 ISA QGA를 지원하는 Mold가 필요합니다.
4. 등록한 존에서 Ready가 표시될 때까지 기다립니다.

### 2. 최초 로그인 준비

초기화 프로그램은 bcrypt 형식을 확인합니다. SHA-512 형식의 해시를 그대로 넣지 마세요. `No Mold seed`가 나타나면 먼저 초기화 데이터를 전달할 수 있는지 점검합니다. 이 실습에서는 ConfigDrive를 지원하는 전용 L2에서 새 VM으로 다시 시험했습니다.

1. **컴퓨트 → SSH 키 쌍**에서 개인 키를 보유한 공개 키를 등록하거나 키 쌍을 만들고 개인 키를 안전한 곳에 저장합니다.
2. VM마다 다른 콘솔 암호를 정합니다. 신뢰할 수 있는 OpenBSD 시스템에서 `encrypt -b 12`를 실행해 암호를 입력합니다. 출력된 `$2b$12$`로 시작하는 해시 전체로 아래 HASH_HERE를 교체합니다. 암호 원문과 개인 키를 사용자 데이터에 넣지 마세요.
3. 아래 내용을 사용자 데이터로 준비합니다. 다른 사용자가 읽을 수 없도록 접근 범위를 제한합니다.


```yaml
#cloud-config
chpasswd:
  users:
    - name: openbsd
      password: 'HASH_HERE'
      type: hash
```


### 3. 가상머신 생성
> 일반망에서는 Mold 가상 라우터만 DHCP와 메타데이터를 제공하는지 먼저 확인합니다. 다른 DHCP 서버가 먼저 응답하면 잘못된 주소를 받거나 사용자 데이터와 로그인 정보가 적용되지 않을 수 있습니다. DHCP 서버를 신뢰할 수 없다면 격리 L2와 ConfigDrive를 사용합니다. 첫 부팅 후 VM의 실제 주소와 Mold NIC 주소가 다르면 네트워크 관리자에게 DHCP 구성을 확인한 뒤 새 VM으로 배포합니다.

1. **컴퓨트 → 가상머신 → 가상머신 추가**를 열고 존과 템플릿을 선택합니다. UEFI / Legacy로 설정하고 Secure Boot는 끕니다. 가상 디스크는 SCSI를 사용합니다.
2. Mold 가상 라우터가 DHCP와 메타데이터를 제공하는 네트워크 또는 ConfigDrive 지원 L2 네트워크를 선택합니다. 신뢰할 수 있는 메타데이터 공급자만 사용합니다. L2에서는 ConfigDrive가 실제로 제공되는지 확인하세요. DHCP가 없으면 최초 부팅 후 콘솔에서 고정 IP를 설정합니다.
3. 준비한 SSH 키 쌍과 사용자 데이터를 선택한 뒤 생성합니다. 첫 부팅이 끝나기 전에 전원을 끄거나 다시 시작하지 마세요.
4. 초기화는 ABLESTACK Tools가 수행합니다. 지원하는 사용자 데이터는 openbsd 계정의 bcrypt 암호, ssh_authorized_keys, runcmd 및 셸 스크립트입니다.

### 4. 콘솔과 SSH 사용

- **가상머신 상세 → 콘솔 보기**에서 login에 `openbsd`, Password에 직접 정한 암호를 입력합니다. 네트워크 연결이 없어도 콘솔에 접근할 수 있습니다.
- **가상머신 상세 → NIC**에서 주소를 확인하고 `ssh -i 개인키경로 openbsd@주소`로 접속합니다. IP가 없는 L2에서는 콘솔에서 `ifconfig vio0`로 NIC를 확인하고 해당 망의 주소와 경로를 설정합니다.
- 관리 작업에는 `doas 명령어`를 사용합니다. 암호 요청 시 openbsd 계정의 콘솔 암호를 입력합니다. root 직접 로그인은 잠겨 있습니다. 최초 로그인 후 필요하면 passwd로 콘솔 암호를 변경합니다. 최초 부팅에 성공한 VM의 사용자 데이터를 수정해도 암호가 다시 설정되지는 않습니다.
- 기본 PF 방화벽 정책은 일반 트래픽을 허용합니다. DHCP 클라이언트는 IPv4 주소 설정에 UDP 68을 사용합니다. 외부에서 접속 가능한 기본 수신 서비스는 SSH(TCP 22)입니다. 루프백 이외의 X11(TCP 6000~6010) 수신과 사용자 ID 55의 외부 송신은 차단됩니다. 서비스 추가 시 PF 규칙과 Mold 보안 그룹에서 접근 범위를 별도로 제한하세요.
- VM이 실행되는 KVM 호스트와의 시간 동기화는 자동입니다. ntpd를 중복 실행하지 마세요. QGA에 연결된 두 번째 직렬 포트는 다른 프로그램에서 사용하지 마세요.
- **가상머신 상세 → 프로세스**에서 목록을 새로 고칩니다. 일반 프로세스는 조회만 가능합니다. Tools의 ablestack_worker가 시작한 비특권 자식만 제어할 수 있습니다.

### 5. 루트 디스크 확장

이 템플릿은 /etc/boot.conf에서 boot /bsd를 실행합니다. 부팅 대기 중 QGA 메시지가 입력되는 것을 방지하려면 이 설정을 유지하세요. 복구 시 Mold에서 같은 버전 설치 ISO를 연결하고 ISO 우선으로 부팅해 Shell을 선택합니다.

먼저 별도 백업을 확보하고 VM을 종료한 뒤 **스토리지 → 볼륨**에서 루트 볼륨의 크기를 늘립니다. 디스크 확장과 파일시스템 확장은 별도 작업입니다. 일반 부팅에서는 FFS가 자동으로 확장되지 않습니다. OpenBSD 설치 매체의 복구 셸에서 기존 EFI와 OpenBSD 영역, 루트 파티션의 시작 섹터를 보존해야 합니다. 확장한 GPT 경계와 disklabel을 확인한 뒤 마운트되지 않은 루트 파일시스템에서 fsck, growfs, fsck 순으로 진행합니다. 재부팅 후 `df -h /`로 확인합니다.


### 6. 운영 전 확인

- 원본 릴리즈를 기반으로 한 이미지입니다. 네트워크를 구성한 후 신뢰할 수 있는 미러를 통해 doas fw_update, doas syspatch, doas pkg_add -u를 실행하고 패치 안내에 따라 재부팅합니다. 업데이트 후 QGA와 프로세스 조회를 다시 확인합니다.
- 업무용 프로세스를 관리하려면 전용 비특권 계정과 포그라운드 실행 파일을 준비합니다. Tools ISO의 README.md에 따라 root 소유의 /usr/local/etc/ablestack-worker.json에 user와 argv를 지정한 뒤 doas rcctl enable ablestack_worker 및 doas rcctl start ablestack_worker를 실행합니다. 기본 상태에서는 이 서비스가 꺼져 있습니다.
- 암호 해시 또는 키가 잘못되어 첫 로그인이 불가능한 경우, 보존할 데이터가 없는 새 VM이라면 사용자 데이터를 바로잡아 원본 템플릿으로 새로 배포합니다. 기존 데이터가 있는 VM은 삭제하지 말고 백업한 뒤 복구 콘솔을 사용합니다.

## 배포 결과 검증 { #verify }

**검증 범위** — KVM 에이전트의 게스트별 가상 장치 구성을 갱신한 뒤 새 VM을 배포해 Mold에서 실행 중 상태를 확인했습니다. ConfigDrive에 VM별 초기 설정을 전달하고 콘솔에서 로그인과 커널 버전, 루트 파일시스템을 확인했습니다. Mold에서 프로세스 목록을 확인하지 못했습니다. 게스트 도구와 해당 OS에 대한 호스트 지원 범위를 확인한 후 재검증해야 합니다.

이 문서의 제작 절차는 해당 이미지의 제작 기록을 기준으로 정리했습니다. 위 결과는 보관한 파일의 무결성을 확인하고 Mold에서 재현한 범위입니다. 설치 원본부터의 신규 제작과 모든 인수 시험을 완료했다는 의미는 아닙니다.

### 등록 상태 확인

Mold에서 등록한 템플릿의 OS 유형과 준비 상태를 파일의 제작 기록과 대조합니다.


![OpenBSD 8.0 템플릿의 KVM 매핑과 준비 상태](../../assets/images/practice/golden/t18.png){ .gui-screen loading=lazy }


### 배포 설정과 결과 확인

가상머신 상세 화면에서 템플릿과 OS 유형을 확인합니다. 펌웨어와 게스트 장치가 제작 기준과 다른 경우에는 입력값과 호스트 지원 범위를 먼저 점검합니다.


![OpenBSD 8.0 배포 대상 템플릿과 OS 유형](../../assets/images/practice/golden/vm18.png){ .gui-screen loading=lazy }


![OpenBSD 8.0 가상머신의 CPU 아키텍처와 부팅 옵션](../../assets/images/practice/golden/mode18.png){ .gui-screen loading=lazy }


![OpenBSD 8.0 최초 배포 VM의 Mold 상태](../../assets/images/practice/golden/state18.png){ .gui-screen loading=lazy }


![OpenBSD 8.0 에이전트 갱신 후 재배포 상태](../../assets/images/practice/golden/retry18.png){ .gui-screen loading=lazy }


![콘솔에서 로그인 계정과 커널 버전, 루트 파일시스템을 확인한 결과](../../assets/images/practice/golden/verified18.png){ .gui-screen loading=lazy }


### 운영 승인 전 확인

[공통 검증표](../02-4.md#acceptance)에 따라 콘솔 로그인과 네트워크를 나누어 확인합니다. 사용권이 허용하는 별도 VM에서 키와 시스템 식별자의 독립성, 시간 동기화, 게스트 도구, 디스크 확장과 재부팅 후 데이터 보존 여부를 확인합니다. 지원하지 않는 항목은 사유와 함께 기록합니다.

[골든 이미지 관리로 돌아가기](../02-4.md) · [Mold 템플릿 관리](../../admin-guide/mold/mold-admin-guide-image-template.md)
