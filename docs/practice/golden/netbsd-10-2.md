# NetBSD 10.2 골든 이미지 { .gui-guide }

설치 대상에 맞는 펌웨어와 디스크 버스를 먼저 확인합니다. 최초 부팅에서 콘솔 계정과 SSH 공개 키가 적용되는지 각각 확인합니다. 이미 승인된 QCOW2를 받았다면 [배포 및 최초 접속](#deploy)으로 이동합니다.

[Europa 게스트 호환성에서 장치와 Mold 기능 확인하기](../../releaseNote/guest-compatibility.md#bsd)

## 시작 전 확인

Mold에서 **NetBSD 10.2 (64-bit)** 유형을 선택할 수 있는지 확인합니다. 해당 항목이 없으면 [공통 준비 절차](../02-4.md#compatibility)에 따라 OS 목록과 KVM 매핑을 확인합니다. 이름이 비슷한 다른 유형으로 대체하면 펌웨어나 장치 구성이 달라질 수 있습니다.

아래 값은 이 예시 리비전의 식별 정보입니다. 직접 제작한 파일은 별도로 해시를 계산하고 전용 기록을 보관합니다.

| 확인 대상 | 기준값 |
| --- | --- |
| QCOW2 파일 | `ABLESTACK-NetBSD-10.2-x86_64-20261227-r3.qcow2` |
| QCOW2 SHA-256 | `63632a990038d0ae3c411db92da35c9b8dd68d4bf0a1b64a08642148ce809ed3` |
| ABLESTACK Tools 제작 ISO | `ABLESTACK-Tools-netbsd-process-342-5dce9b5.iso` |
| Tools ISO SHA-256 | `d835bba718e4a4a4206faba6b7655e4490f2a862130b954e1b02afc2c9f7447b` |

Mold **이미지 → ISO**에서 위 매체를 먼저 확인합니다. [Tools v0.11.1 배포 파일](https://github.com/ablecloud-team/ablestack-qemu-exec-tools/releases/tag/v0.11.1)은 같은 버전에서도 교체될 수 있습니다. 기록한 빌드가 없으면 동일한 해시의 보관본을 찾습니다. 새 빌드로 바꿀 때는 해당 릴리즈의 `SHA256SUMS`와 호스트 패키지 호환성을 확인하고 새 리비전으로 시험합니다.

## 제작 절차 { #build }

!!! warning "제작 VM 전용 작업"
    [전용 VM 준비와 일반화 전 점검](../02-4.md#seal)을 먼저 확인합니다. 일반화로 계정과 키가 초기화되므로 업무 VM에서 실행하지 않습니다. 캡처할 VM은 종료 후 자동으로 다시 시작하지 않도록 설정합니다.

### 1. 원본과 작업 VM

1. [공식 배포 디렉터리](https://cdn.netbsd.org/pub/NetBSD/NetBSD-10.2/images/)에서 NetBSD-10.2-amd64-live.img.gz와 SHA512를 받습니다. 해당 파일의 SHA-512를 대조한 뒤 압축을 해제합니다.
2. 작업 PC에서 `qemu-img convert -f raw -O qcow2 NetBSD-10.2-amd64-live.img base.qcow2`와 `qemu-img resize base.qcow2 6G`를 실행합니다.
3. **이미지 → 템플릿 → 로컬에서 템플릿 업로드**로 base.qcow2를 비공개로 등록합니다. KVM, x86_64, QCOW2, NetBSD 10.2 (64-bit)를 지정합니다. **컴퓨트 → 가상머신 → 가상머신 추가**에서 이 원본과 SCSI, BIOS (Legacy), Secure Boot 사용 안 함을 선택합니다. 원본 root 암호가 비어 있으므로 외부 접근이 차단된 작업망에서만 실행합니다.
4. **콘솔 보기**에서 자동 확장 및 재부팅 후 root로 로그인합니다. `uname -sr`, `df -h /`, `dmesg | grep 0x2f8`로 버전과 용량, COM2를 확인합니다.

### 2. 설치와 초기화

1. 공식 pkgsrc amd64 10.0 바이너리 저장소의 opendoas-6.8.2nb3.tgz를 읽기 전용 CD에 담아 Mold의 **이미지 → ISO**에 비공개로 등록합니다. VM에서 **ISO 연결** 후 콘솔에서 아래 명령을 실행하고 ISO를 분리합니다.


```sh
mount -t cd9660 /dev/cd0a /mnt
pkg_add /mnt/opendoas-6.8.2nb3.tgz
umount /mnt
```


2. **ISO 연결**에서 NetBSD 통합 ABLESTACK Tools ISO를 선택합니다. 아래 명령을 한 콘솔 세션에서 실행합니다. 계정 잠금 후에는 최초 사용자 데이터 적용 전까지 다시 로그인할 수 없습니다. 기존 운영 VM에 이미지 제작 명령을 실행하지 마세요.


```sh
mount -t cd9660 /dev/cd0a /mnt
sh /mnt/install-netbsd.sh --golden-image
umount /mnt
set -eu
export PATH=/sbin:/usr/sbin:/bin:/usr/bin:/usr/pkg/bin
test "$(uname -s)" = NetBSD
test -f /etc/ablestack-firstboot
test -x /usr/local/libexec/ablestack-clock
test -x /usr/pkg/bin/doas
test -x /etc/rc.d/qemu_guest_agent
echo 'permit :wheel as root' >/usr/pkg/etc/doas.conf
chmod 600 /usr/pkg/etc/doas.conf
if [ ! -e /etc/pam.d/doas ];then
 printf 'auth required pam_unix.so\naccount include system\nsession include system\n' >/etc/pam.d/doas
fi
echo 'export PATH=$PATH:/usr/pkg/bin:/usr/pkg/sbin' >>/home/netbsd/.profile
echo 'export PATH=$PATH:/usr/pkg/bin:/usr/pkg/sbin' >>/etc/profile
test ! -e /home/netbsd/.ssh/authorized_keys
test ! -e /root/.ssh/authorized_keys
awk -F: '$3==0 || $1=="netbsd" {if ($2!~"^[*]+$") exit 1;print $1,"locked"}' /etc/master.passwd
/usr/sbin/sshd -T|tr A-Z a-z|grep -E '^(passwordauthentication|permitrootlogin|kbdinteractiveauthentication)'
rcorder /etc/rc.d/* | grep -E 'ablestack|qemu_guest_agent|sshd'
echo 'rpcbind=NO' >>/etc/rc.conf
echo 'mdnsd=NO' >>/etc/rc.conf
echo 'dhcpcd_flags="-q -b"' >>/etc/rc.conf


rm -f /etc/ssh/ssh_host_* /var/db/dhcpcd/*.lease* /var/db/dhcpcd/duid /var/db/dhcpcd/secret /var/db/dhcpcd*.lease* /var/db/entropy-file /root/.history /root/.sh_history /var/run/ablestack-boot-id
for f in /var/log/authlog /var/log/messages /var/log/wtmp /var/log/lastlog /var/log/wtmpx /var/log/lastlogx /var/mail/root;do
 if test -f "$f";then : >"$f";fi
done
sync
echo SEALED
shutdown -p now
```


### 3. 템플릿 저장과 재사용

VM이 정지하면 ISO를 분리합니다. **스토리지 → 볼륨 → 루트 볼륨 → 템플릿 생성**에서 NetBSD 10.2 (64-bit), 비공개, SSH 키 허용, 비밀번호 관리 끔을 선택합니다. **이미지 → 템플릿**에서 Ready 상태를 확인하고 다운로드합니다. `qemu-img check`와 `qemu-img info`로 무결성과 외부 backing file이 없는지 확인하고 체크섬을 생성합니다.


```sh
sha256sum ABLESTACK-NetBSD-10.2-x86_64-20261227-r3.qcow2 >ABLESTACK-NetBSD-10.2-x86_64-20261227-r3.qcow2.sha256
```


[배포 절차](#deploy)에 따라 새로 등록하고 다른 키와 콘솔 암호를 사용해 일반망 및 ConfigDrive L2에서 최초 부팅을 확인합니다. 제작용 VM과 원본을 정리하기 전 재사용 가능 여부를 확인합니다.

## 배포 및 최초 접속 { #deploy }

로그인 계정은 `netbsd`입니다. 콘솔에는 아래에서 정한 암호를, SSH에는 VM별 개인 키를 사용합니다. 공통 암호는 없습니다. 첫 부팅 때 콘솔 암호를 빠뜨리면 SSH 장애 시 로그인할 수 없습니다. 이미 등록한 템플릿이라면 2단계부터 시작합니다.

### 1. Mold에 템플릿 등록

1. 이 폴더에서 PowerShell을 열어 파일이 온전한지 확인합니다. 결과가 True일 때만 진행합니다.


```powershell
$f = '.\ABLESTACK-NetBSD-10.2-x86_64-20261227-r3.qcow2'
(Get-FileHash $f -Algorithm SHA256).Hash -eq ((Get-Content "$f.sha256" -First 1) -split '\s+')[0]
```


2. Mold의 **이미지 → 템플릿 → 로컬에서 템플릿 업로드**에서 QCOW2 파일을 선택합니다. 로컬 업로드가 없으면 관리 서버가 접근할 수 있는 임시 다운로드 주소를 준비하고 **URL로 템플릿 등록**을 사용합니다.
3. 존을 선택하고 KVM, x86_64, QCOW2, **NetBSD 10.2 (64-bit)**를 지정합니다. SSH 키 사용을 켜고 비밀번호 관리, 공개, 추천은 끕니다. 해당 OS와 ISA QGA를 지원하는 Mold가 필요합니다.
4. 등록한 존에서 Ready가 표시될 때까지 기다립니다.

### 2. 최초 로그인 준비

초기화 프로그램은 bcrypt 형식을 확인합니다. SHA-512 형식의 해시를 그대로 넣지 마세요. `No Mold seed`가 나타나면 먼저 초기화 데이터를 전달할 수 있는지 점검합니다. 이 실습에서는 ConfigDrive를 지원하는 전용 L2에서 새 VM으로 다시 시험했습니다.

1. **컴퓨트 → SSH 키 쌍**에서 개인 키를 보유한 공개 키를 등록하거나 키 쌍을 만들고 개인 키를 안전한 곳에 저장합니다.
2. VM마다 다른 콘솔 암호를 정합니다. UTF-8 기준 72바이트 이하로 입력하세요. 신뢰할 수 있는 PC에서 Python 3과 bcrypt 모듈이 준비된 경우 아래 명령을 실행하고 콘솔 암호를 입력합니다.

   `python -c "import bcrypt,getpass; print(bcrypt.hashpw(getpass.getpass().encode(),bcrypt.gensalt(12)).decode())"`

   출력된 `$2b$12$`로 시작하는 해시 전체로 아래 HASH_HERE를 교체합니다. 암호 원문과 개인 키를 사용자 데이터에 넣지 마세요.

3. 아래 내용을 사용자 데이터로 준비합니다. 다른 사용자가 읽을 수 없도록 접근 범위를 제한합니다.


```yaml
#cloud-config
chpasswd:
  users:
    - name: netbsd
      password: 'HASH_HERE'
      type: hash
```


### 3. 가상머신 생성
> 일반망에서는 Mold 가상 라우터만 DHCP와 메타데이터를 제공하는지 먼저 확인합니다. 다른 DHCP 서버가 먼저 응답하면 잘못된 주소를 받거나 사용자 데이터와 로그인 정보가 적용되지 않을 수 있습니다. DHCP 서버를 신뢰할 수 없다면 격리 L2와 ConfigDrive를 사용합니다. 첫 부팅 후 VM의 실제 주소와 Mold NIC 주소가 다르면 네트워크 관리자에게 DHCP 구성을 확인한 뒤 새 VM으로 배포합니다.

1. **컴퓨트 → 가상머신 → 가상머신 추가**를 열고 존과 템플릿을 선택합니다. BIOS (Legacy), Secure Boot 사용 안 함으로 설정합니다. 가상 디스크는 SCSI를 사용합니다.
2. Mold 가상 라우터가 DHCP와 메타데이터를 제공하는 네트워크 또는 ConfigDrive 지원 L2 네트워크를 선택합니다. 신뢰할 수 있는 메타데이터 공급자만 사용합니다. L2에서는 ConfigDrive가 실제로 제공되는지 확인하세요. DHCP가 없으면 최초 부팅 후 콘솔에서 고정 IP를 설정합니다.
3. 준비한 SSH 키 쌍과 사용자 데이터를 선택한 뒤 생성합니다. 첫 부팅이 끝나기 전에 전원을 끄거나 다시 시작하지 마세요.
4. 초기화는 ABLESTACK Tools가 수행합니다. 지원하는 사용자 데이터는 netbsd 계정의 bcrypt 암호, ssh_authorized_keys, runcmd 및 셸 스크립트입니다.


### 4. 첫 로그인과 관리자 권한

- **컴퓨트 → 가상머신 → 해당 VM → 콘솔 보기**를 엽니다. 부팅이 완료된 뒤 Enter를 누르고 login 프롬프트에 `netbsd`, Password 프롬프트에 해시 생성 시 사용한 암호 원문을 입력합니다. 암호를 입력하는 동안 화면에는 글자가 표시되지 않습니다.
- `id`와 `hostname`으로 로그인과 초기화를 확인합니다. 관리자 작업은 `/usr/pkg/bin/doas id`처럼 실행하고 netbsd 계정의 암호로 인증합니다. root의 직접 로그인은 잠겨 있습니다.
- 격리 L2에 DHCP가 없다면 콘솔에서 `ifconfig -a`로 인터페이스를 확인합니다. 예를 들어 `/usr/pkg/bin/doas ifconfig vioif0 inet 192.0.2.10/24 up`으로 임시 주소를 줄 수 있습니다. 실제 네트워크에 맞게 주소를 바꾸고 영구 설정은 /etc/ifconfig.vioif0 및 /etc/rc.conf에서 관리합니다.
- IP를 확보한 뒤 SSH는 `ssh -i 개인키파일 netbsd@VM주소`로 접속합니다. 콘솔에서 `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub`로 서버 지문을 확인합니다.
- 초기 로그인 정보를 누락한 새 VM은 사용자 데이터를 수정해 다시 생성합니다. 보존할 데이터가 있는 VM은 삭제하지 말고 백업 후 설치 미디어의 복구 셸을 사용합니다.

### 5. 방화벽과 서비스

기본 이미지에서 NPF 필터링은 꺼져 있습니다. 게스트 방화벽의 기본 차단 규칙은 없습니다. SSH는 IPv4와 IPv6의 TCP 22에서 공개키만 허용합니다. DHCP 사용 시 클라이언트 UDP 68과 IPv6 사용 시 UDP 546의 응답을 허용하세요. 외부에 공개할 서버 포트가 아닙니다. Mold 네트워크 ACL과 보안 그룹에서 관리 주소만 SSH에 접근하도록 제한하세요. QGA와 시간 보정에는 TCP나 UDP 포트를 추가할 필요가 없습니다.

### 6. 운영

- **스토리지 → 볼륨**에서 백업 후 정지한 VM의 루트 볼륨을 늘리고 VM을 시작합니다. 자동 확장으로 한 번 더 재부팅될 수 있습니다. 콘솔에서 `df -h /`로 확인하세요. 축소는 지원하지 않습니다.
- 현재 호스트의 주기적 시간 보정이 자동으로 적용되도록 NetBSD 지원 Mold와 호스트 패키지를 함께 사용합니다. COM2를 다른 용도로 바꾸거나 게스트 NTP를 켜지 마세요.
- **가상머신 → 프로세스**에서 목록을 새로 고칩니다. 일반 프로세스는 조회만 가능합니다. 제어가 필요하면 Tools ISO의 README.md를 따라 전용 비특권 계정과 실행 파일로 ablestack_worker를 설정합니다.
- 10.2 공식 MBR 이미지에서 부팅 중 MBR partition #1 메시지가 표시될 수 있습니다. 부팅 후 `df -h /`에서 /dev/sd0a의 실제 용량을 확인하세요.

## 배포 결과 검증 { #verify }

**검증 범위** — 일반망에서 초기화 데이터가 전달되지 않아 격리 L2의 ConfigDrive로 다시 배포했습니다. SHA-512 형식은 초기화 프로그램이 거절했습니다. VM별 bcrypt 해시를 사용했을 때 콘솔에서 netbsd 계정으로 로그인해 OS 버전과 루트 크기, sshd 실행을 확인했습니다. SSH 원격 접속은 별도 확인이 필요합니다. Mold에서 프로세스 목록을 확인하지 못했습니다. 게스트 도구와 해당 OS에 대한 호스트 지원 범위를 확인한 후 재검증해야 합니다.

이 문서의 제작 절차는 해당 이미지의 제작 기록을 기준으로 정리했습니다. 위 결과는 보관한 파일의 무결성을 확인하고 Mold에서 재현한 범위입니다. 설치 원본부터의 신규 제작과 모든 인수 시험을 완료했다는 의미는 아닙니다.

### 등록 상태 확인

Mold에서 등록한 템플릿의 OS 유형과 준비 상태를 파일의 제작 기록과 대조합니다.


![NetBSD 10.2 템플릿의 KVM 매핑과 준비 상태](../../assets/images/practice/golden/t12.png){ .gui-screen loading=lazy }


### 배포 설정과 결과 확인

가상머신 상세 화면에서 템플릿과 OS 유형을 확인합니다. 펌웨어와 게스트 장치가 제작 기준과 다른 경우에는 입력값과 호스트 지원 범위를 먼저 점검합니다.


![NetBSD 10.2 배포 대상 템플릿과 OS 유형](../../assets/images/practice/golden/vm12.png){ .gui-screen loading=lazy }


![NetBSD 10.2 최초 배포 VM의 Mold 상태](../../assets/images/practice/golden/state12.png){ .gui-screen loading=lazy }


![ConfigDrive로 초기화한 뒤 콘솔 계정과 루트 파일시스템 확인](../../assets/images/practice/golden/ncheck12.png){ .gui-screen loading=lazy }


### 운영 승인 전 확인

[공통 검증표](../02-4.md#acceptance)에 따라 콘솔 로그인과 네트워크를 나누어 확인합니다. 사용권이 허용하는 별도 VM에서 키와 시스템 식별자의 독립성, 시간 동기화, 게스트 도구, 디스크 확장과 재부팅 후 데이터 보존 여부를 확인합니다. 지원하지 않는 항목은 사유와 함께 기록합니다.

[골든 이미지 관리로 돌아가기](../02-4.md) · [Mold 템플릿 관리](../../admin-guide/mold/mold-admin-guide-image-template.md)
