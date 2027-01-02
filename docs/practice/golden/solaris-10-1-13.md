# Solaris 10 1/13 골든 이미지 { .gui-guide }

버전에 맞는 가상 장치와 부팅 방식을 먼저 확인합니다. VM에서 네트워크 설정과 시간 동기화를 확인한 뒤 배포 여부를 결정합니다. 이미 승인된 QCOW2를 받았다면 [배포 및 최초 접속](#deploy)으로 이동합니다.

!!! warning "이미지 사용 범위"
    이 예시는 비공개 시험용입니다. 원본 사용권에서 허용한 환경과 기간, 실행 수량을 확인한 뒤 제작합니다. 구독 정보와 제품 키를 이미지에 포함하지 않습니다.

[Europa 게스트 호환성에서 장치와 Mold 기능 확인하기](../../releaseNote/guest-compatibility.md#unix)

## 시작 전 확인

Mold에서 **Solaris 10 1/13 (64-bit)** 유형을 선택할 수 있는지 확인합니다. 해당 항목이 없으면 [공통 준비 절차](../02-4.md#compatibility)에 따라 OS 목록과 KVM 매핑을 확인합니다. 이름이 비슷한 다른 유형으로 대체하면 펌웨어나 장치 구성이 달라질 수 있습니다.

아래 값은 이 예시 리비전의 식별 정보입니다. 직접 제작한 파일은 별도로 해시를 계산하고 전용 기록을 보관합니다.

| 확인 대상 | 기준값 |
| --- | --- |
| 설치 매체 예시 | `sol-10-u11-ga-x86-dvd.iso` |
| 설치 매체 SHA-256 | `e8b86de15de374f93d356a6cc4c73952a365294fe82aa0f278cd028054ad57ea` |
| QCOW2 파일 | `ABLESTACK-Solaris-10-1-13-x86-64-r3.qcow2` |
| QCOW2 SHA-256 | `d4ab1665e1df6b6361431c92fffb355fcb35ecaf317916e02bc1f3b45bb65e27` |
| ABLESTACK Tools 제작 ISO | `ABLESTACK-Tools-solaris-process-351-d149c99.iso` |
| Tools ISO SHA-256 | `86176e953a8a03a83b93167e6c1c5c761494e57491651d8d856cbe9bc3610b5f` |

Mold **이미지 → ISO**에서 위 매체를 먼저 확인합니다. [Tools v0.11.1 배포 파일](https://github.com/ablecloud-team/ablestack-qemu-exec-tools/releases/tag/v0.11.1)은 같은 버전에서도 교체될 수 있습니다. 기록한 빌드가 없으면 동일한 해시의 보관본을 찾습니다. 새 빌드로 바꿀 때는 해당 릴리즈의 `SHA256SUMS`와 호스트 패키지 호환성을 확인하고 새 리비전으로 시험합니다.

## 제작 절차 { #build }

!!! warning "제작 VM 전용 작업"
    [전용 VM 준비와 일반화 전 점검](../02-4.md#seal)을 먼저 확인합니다. 일반화로 계정과 키가 초기화되므로 업무 VM에서 실행하지 않습니다. 캡처할 VM은 종료 후 자동으로 다시 시작하지 않도록 설정합니다.

비공개 개발·이관 시험에 허용된 Oracle Solaris 10 1/13 x86 설치 DVD를 직접 확보합니다. 설치본과 결과 이미지를 외부에 게시하지 마세요. 신규 제작에서는 신뢰하는 출처의 유지보수 버전을 우선 검토하고 릴리즈 서명과 체크섬을 확인합니다. 아래 버전은 이 이미지의 재현 기준입니다.

### 1. Mold에서 제작 VM 만들기

- **이미지 → ISO → ISO 등록**에서 Oracle 설치 DVD를 비공개로 등록합니다. ABLESTACK Tools는 Solaris 10과 11을 함께 지원하는 Solaris 통합 ISO를 사용합니다.
- **컴퓨트 → 가상머신 → 가상머신 추가**에서 ISO 설치와 **Solaris 10 1/13 (64-bit)**를 선택하고 전용 격리망, 2 vCPU, 메모리 4 GiB, 빈 32 GiB ROOT 볼륨을 지정합니다. BIOS를 선택합니다.
- i440FX + SeaBIOS, PCI 슬롯 4의 ICH9 AHCI와 SATA 포트 0, 슬롯 3의 E1000, IDE CD/DVD, 게스트 관리용 COM2가 제공되는 환경이 필요합니다. 설치 디스크는 SATA 한 개만 둡니다. 설치 후 컨트롤러 변경은 부팅 경로를 깨뜨릴 수 있습니다.
- **콘솔 보기**에서 텍스트 설치를 시작합니다. US-English, 기본 네트워크 e1000g0, 제작 중에만 쓰는 주소와 호스트 이름, UTC 및 임시 관리자 암호를 지정합니다. 원격 서비스는 제한합니다. Oracle 등록 및 라이선스는 조직의 승인 범위에서 진행합니다.
- 표준 신규 설치, Core System Support, ZFS, 전체 SATA 디스크, rpool, /와 /var 통합, 기본 스왑과 덤프 볼륨을 사용합니다. 별도 데이터 슬라이스를 만들지 않습니다. 설치 완료 후 ISO를 분리하고 재부팅해 root로 로그인합니다.

### 2. 기본 패키지와 런타임

다시 설치 DVD를 연결합니다. 콘솔에서 root로 실행합니다. 광학 장치 이름을 iostat -En으로 확인하여 아래 경로를 조정하세요.


```sh
mount -F hsfs -o ro /dev/dsk/c0t0d0s2 /mnt
cd /mnt/Solaris_10/Product
pkgadd -d . SUNWbash SUNWgzip SUNWzlib SUNWarc SUNWarcr SUNWhea SUNWlibm SUNWlibms SUNWbtool SUNWtoo SUNWsprot SUNWgccruntime SUNWgcc SUNWgmake SUNWsshcu SUNWsshdr SUNWsshdu SUNWsshr SUNWsshu SUNWopensslr SUNWopenssl-libraries SUNWopenssl-include
cd /
umount /mnt
```


기존 패키지는 건너뛰고 의존성을 먼저 충족합니다. Python 3.9.25, LibreSSL 4.2.1, OpenSSH Portable 10.2p1의 원본 압축 파일을 읽기 전용 매체로 전달합니다. 각각 Python-3.9.25, libressl-4.2.1, openssh-10.2p1 디렉터리로 /var/tmp 아래에 압축을 풉니다. 다음은 /usr/bin/bash에서 실행합니다.


```bash
set -e
export PATH=/usr/sfw/bin:/usr/ccs/bin:/usr/bin:/usr/sbin
export GREP=/usr/bin/grep MAKE=gmake
export CC='gcc -m64 -std=gnu99' CFLAGS='-O1 -fPIC'
export LDFLAGS='-m64 -L/usr/lib/amd64 -lsocket -lnsl -lrt'
cd /var/tmp/Python-3.9.25
ax_cv_c_float_words_bigendian=no ./configure --prefix=/opt/ablepython --without-ensurepip --disable-ipv6
gmake -j3 && gmake install
ln -s /opt/ablepython/bin/python3 /usr/bin/python3
python3 -I -c 'import hashlib,struct,subprocess,termios,time,zlib; assert struct.calcsize("P")==8'
cd /var/tmp/libressl-4.2.1
./configure --prefix=/opt/abletls --disable-shared --disable-asm --disable-tests --disable-dependency-tracking
gmake -j3 install
cd /var/tmp/openssh-10.2p1
useradd -s /bin/false -d /var/empty sshd
LIBS='-lresolv -ldl -lsocket -lnsl -lrt' ./configure --prefix=/opt/openssh --with-ssl-dir=/opt/abletls --with-privsep-user=sshd --with-privsep-path=/var/empty --without-pam
gmake -j3 && gmake install-nokeys
cd /
```


이 레거시 환경의 Python은 Tools 전용입니다. _ctypes와 _crypt 확장은 포함되지 않습니다. 관리자 접근은 콘솔을 사용하며 원격 접속은 OpenSSH 공개 키 인증으로 제한합니다.

### 3. 일반 계정과 SSH 설정

VM 콘솔을 유지한 상태로 다음을 Bash에서 실행합니다.


```bash
svcadm disable -s svc:/network/smtp:sendmail
mkdir -p /export/home
useradd -m -d /export/home/solaris -s /usr/bin/bash solaris
mkdir -p /export/home/solaris/.ssh
chown solaris /export/home/solaris/.ssh
chmod 700 /export/home/solaris/.ssh
sed 's/^CRYPT_DEFAULT=.*/CRYPT_DEFAULT=6/' /etc/security/policy.conf >/tmp/policy.new
cat /tmp/policy.new >/etc/security/policy.conf
svcadm disable -s ssh
mkdir -p /var/empty
chmod 755 /var/empty
cat >/opt/openssh/etc/sshd_config <<'CONFIG'
Port 22
HostKey /opt/openssh/etc/ssh_host_ed25519_key
PermitRootLogin no
AllowUsers solaris
PasswordAuthentication no
KbdInteractiveAuthentication no
PubkeyAuthentication yes
AuthenticationMethods publickey
AuthorizedKeysFile .ssh/authorized_keys
Subsystem sftp internal-sftp
CONFIG
cat >/opt/openssh/start <<'RUN'
#!/usr/bin/bash
set -eu
if [ ! -s /opt/openssh/etc/ssh_host_ed25519_key ];then
 /opt/openssh/bin/ssh-keygen -q -t ed25519 -N '' -f /opt/openssh/etc/ssh_host_ed25519_key
fi
exec /opt/openssh/sbin/sshd -f /opt/openssh/etc/sshd_config
RUN
chmod 555 /opt/openssh/start
svccfg -s svc:/network/ssh setprop start/exec = astring: /opt/openssh/start
svcadm refresh ssh
svcadm enable -s ssh
svcs -p ssh
```


### 4. Tools 설치와 이미지 봉인

**VM 상세 → ISO 연결**에서 Solaris 통합 Tools ISO를 선택합니다. root로 아래 명령을 실행합니다.


```bash
mount -F hsfs -o ro /dev/dsk/c0t0d0s2 /mnt
/usr/bin/bash /mnt/install-solaris.sh
cd /
umount /mnt
svcs -xv
svcs application/ablestack-agent application/ablestack-init
zpool status rpool
```


agent와 init의 online 상태를 확인합니다. worker는 관리할 프로그램을 지정한 경우에만 활성화합니다. 제작에 사용한 키와 소스 파일을 제거합니다.

Mold에서 두 IDE 광학 장치가 연결된 상태로 devfsadm -c disk를 실행합니다. ls -l /dev/dsk/*p0 결과에서 ide@1/sd@0,0과 ide@1/sd@1,0 링크를 모두 확인한 다음 ISO를 분리하세요. 장치 번호는 설치 순서에 따라 다릅니다. 이 문서의 c0t0d0s2도 실제 DVD 장치명으로 바꿉니다. 다른 환경에서 옮겨 온 이미지라면 더 이상 사용하지 않는 이전 DVD 링크를 확인하고 정리합니다. 루트 디스크 링크는 유지합니다.

아래 명령은 기본 호스트 파일을 새로 만들고 임시 암호와 SSH 호스트 키를 지웁니다. 전용 제작 VM 콘솔에서만 bash로 실행하세요. 부팅 아카이브가 갱신되고 종료될 때 자동으로 다시 부팅되지 않도록 합니다.


```bash
set -eu
export PATH=/usr/bin:/usr/sbin
cd /
devfsadm -c disk
ls -l /dev/dsk/*p0
test "$(svcs -Ho state application/ablestack-init)" = online

svcadm disable svc:/network/smtp:sendmail svc:/network/sendmail-client:default
routeadm -d ipv4-routing -u
ifconfig e1000g0 dhcp drop || :
rm -f /etc/dhcp/e1000g0.dhc /etc/dhcp/e1000g0.dhc6 /var/db/ablestack-firstboot.done
printf '::1 localhost\n127.0.0.1 localhost loghost\n' >/etc/inet/hosts
test ! -f /usr/local/etc/ablestack-worker.json
test ! -f /export/home/solaris/.ssh/authorized_keys
svcadm disable -st ssh
rm -f /etc/ssh/ssh_host_{rsa,dsa}_key{,.pub} /opt/openssh/etc/ssh_host_ed25519_key{,.pub}
passwd -N root
passwd -N solaris
cp -p /etc/shadow /etc/oshadow
echo 'solaris10' >/etc/nodename
: >/etc/hostname.e1000g0
echo 'primary wait 45' >/etc/dhcp.e1000g0
eeprom console=text
touch /var/db/ablestack-firstboot
chmod 600 /var/db/ablestack-firstboot
rm -f /root/.bash_history /.bash_history /tmp/ab.b64 /var/tmp/grow10.py
bootadm update-archive
sync
echo SEALED
halt
```


### 5. 템플릿 보관

제작 VM을 다시 시작하지 않습니다. **스토리지 → 볼륨 → ROOT 볼륨 → 템플릿 생성**에서 OS와 비공개 설정을 확인하고 SSH 키 사용 및 다운로드를 허용합니다. **이미지 → 템플릿**에서 Ready가 되면 다운로드하고 SHA-256을 별도 파일에 저장합니다. [배포 절차](#deploy)의 절차로 새 VM에서 사용합니다.

## 배포 및 최초 접속 { #deploy }

Oracle 사용권이 허용하는 비공개 개발·이관 호환성 시험에만 사용합니다. 외부 공유와 운영 배포를 금지합니다. 로그인 계정은 solaris입니다. 공통 암호가 없으므로 VM을 만들 때 SSH 키와 콘솔용 사용자 데이터를 함께 지정하세요.

### 1. Mold에서 템플릿 등록

1. 이 폴더에서 PowerShell을 열어 아래 결과가 True인지 확인합니다.

    $f = '.\ABLESTACK-Solaris-10-1-13-x86-64-r3.qcow2'
    (Get-FileHash $f -Algorithm SHA256).Hash -eq ((Get-Content "$f.sha256" -First 1) -split '\s+')[0]

2. Mold의 **이미지 → 템플릿 → 로컬에서 템플릿 업로드**에서 QCOW2를 선택합니다. URL로 등록하는 경우에는 해당 존의 보조 스토리지 VM만 접근할 수 있는 임시 주소를 사용합니다.
3. 존, KVM, x86_64, QCOW2를 선택하고 OS를 **Solaris 10 1/13 (64-bit)**로 지정합니다. 이 항목이 없으면 먼저 Solaris 10 지원 Mold를 적용합니다. 이름이 비슷한 Sun Solaris 10 유형은 이 이미지에 필요한 장치 설정을 보장하지 않습니다.
4. SSH 키 사용을 켜고 공개·추천·비밀번호 관리는 끕니다. 등록된 템플릿이 해당 존에서 Ready가 될 때까지 기다립니다.

### 2. 첫 로그인 준비

Mold의 DHCP·사용자 데이터 서비스를 쓰는 네트워크에서는 동일 브로드캐스트 도메인에 다른 DHCP 서버가 없어야 합니다. 다른 DHCP 서버가 거부 응답을 보내면 IP 할당과 초기화가 실패할 수 있습니다. DHCP가 없는 격리 L2에서는 ConfigDrive 사용자 데이터 서비스를 제공하는 네트워크 오퍼링을 선택하고 아래 고정 주소 설정을 추가하세요.

1. **컴퓨트 → SSH 키 쌍**에서 개인 키를 갖고 있는 Ed25519 공개 키를 등록합니다. 개인 키는 로컬에 보관합니다.
2. 신뢰하는 PC에서 OpenSSL의 아래 명령을 실행해 VM 전용 암호를 두 번 입력합니다. 출력된 $6$로 시작하는 해시 전체를 복사합니다. 암호 원문은 Mold에 입력하지 않습니다.

    openssl passwd -6

3. **컴퓨트 → 사용자 데이터**에 아래 셸 스크립트를 등록합니다. HASH_HERE를 복사한 해시로 바꾸고 따옴표는 유지합니다. 첫 줄 앞에는 공백을 넣지 않습니다. LF 줄바꿈을 사용합니다. ABLESTACK의 SMF 초기화 서비스가 최초 부팅 시 관리자 권한으로 한 번 실행합니다. cloud-config YAML은 지원하지 않습니다.


```sh
#!/bin/sh
set -eu
/usr/bin/python3 -I - <<'PY'
import os, pathlib, tempfile
p=pathlib.Path('/etc/shadow')
rows=p.read_text().splitlines()
i,=[i for i,r in enumerate(rows) if r.startswith('solaris:')]
a=rows[i].split(':')
a[1]='HASH_HERE'
rows[i]=':'.join(a)
s=p.stat()
with tempfile.NamedTemporaryFile('w',dir='/etc',delete=False) as f:
    f.write('\n'.join(rows)+'\n')
    os.fchown(f.fileno(),s.st_uid,s.st_gid)
    os.fchmod(f.fileno(),s.st_mode & 0o777)
    f.flush()
    os.fsync(f.fileno())
os.replace(f.name,p)
PY
```


필요한 경우 root 콘솔 암호도 별도로 설정합니다. 위 Python 블록을 한 번 더 넣어 solaris: 대신 root:를 지정하고 다른 해시를 사용하세요. root SSH 로그인은 허용하지 않습니다.

일반망에서는 DHCP와 Mold 메타데이터를 사용합니다. DHCP 없는 L2에서는 **ConfigDrive 지원 네트워크**를 선택하고 위 스크립트 끝에 아래 내용을 덧붙입니다. 예제 IP 세 곳과 넷마스크 두 곳을 실제 할당값으로 교체합니다. 첫 기동 때 주소가 없는 상태에서 시작된 RPC 서비스가 있으면 주소와 호스트 이름을 등록한 다음 아래 스크립트가 바인더와 해당 서비스를 초기화합니다. 다른 서브넷으로 통신하려면 게이트웨이를 /etc/defaultrouter에 등록합니다.


```sh
/usr/sbin/ifconfig e1000g0 dhcp drop || :
rm -f /etc/dhcp.e1000g0
echo '192.0.2.91 netmask 255.255.255.0 broadcast + up' >/etc/hostname.e1000g0
/usr/sbin/ifconfig e1000g0 192.0.2.91 netmask 255.255.255.0 broadcast + up
echo "192.0.2.91 `/usr/bin/hostname`" >>/etc/inet/hosts
sleep 8
/usr/sbin/svcadm restart svc:/network/rpc/bind:default
sleep 5
for s in svc:/network/rpc/gss:default svc:/network/security/ktkt_warn:default svc:/network/rpc-100235_1/rpc_ticotsord:default
do
    if [ "`/usr/bin/svcs -Ho state "$s"`" = maintenance ]; then
        /usr/sbin/svcadm clear "$s"
    fi
done
```


### 3. VM 생성과 로그인

1. **컴퓨트 → 가상머신 → 가상머신 추가**에서 등록한 템플릿과 네트워크를 선택합니다. 메모리는 4 GiB 이상으로 지정합니다. 가상 CPU를 2개 할당해도 Solaris에서 하나만 인식할 수 있습니다. 부팅 후 `/usr/sbin/psrinfo -pv`로 확인합니다. BIOS 부팅을 사용합니다. Solaris 10에는 UEFI Secure Boot를 사용하지 않습니다.
2. SSH 키 쌍과 위 사용자 데이터를 연결하고 VM을 생성합니다. i440FX, ICH9 AHCI SATA, E1000 및 호스트 시각 동기화는 Mold가 자동으로 적용합니다. 디스크 컨트롤러를 바꾸지 마세요. 복제본에서 hostid가 같을 수 있으므로 장비 식별에는 Mold VM UUID를 사용하세요.
3. **VM 상세 → 콘솔 보기**에서 첫 부팅 시 장치 검색과 네트워크 초기화에 몇 분 걸릴 수 있습니다. 격리망에서는 DHCP 경고가 나와도 ConfigDrive 처리까지 기다리세요. 로그인 프롬프트가 초기화보다 먼저 보일 수 있습니다. 사용자 이름 solaris와 해시 생성에 사용한 암호로 로그인합니다. SSH가 불가능해도 콘솔을 이용할 수 있습니다. 키보드는 US-English입니다.
4. 일반망은 **VM 상세 → NIC**에서 IP를 확인하고, 격리 L2는 사용자 데이터에 입력한 고정 주소를 사용해 개인 키로 접속합니다.

    ssh -i 개인키경로 solaris@VM주소

SSH 호스트 키는 VM별로 생성됩니다. 콘솔에서 확인한 호스트 키와 대조하세요. SSH 암호 로그인은 꺼져 있습니다. 최초 입력을 누락했다면 데이터 저장 전에 올바른 사용자 데이터와 키를 연결한 새 VM을 만드세요. 재부팅으로 초기 설정이 반복되지는 않습니다.

### 4. 네트워크 접근과 관리

- OpenSSH TCP 22가 공개 키 인증을 받습니다. 신뢰하는 관리 대역으로만 인바운드를 제한하세요.
- Solaris의 RPC 바인더는 로컬 전용 설정이지만 TCP/UDP 111에 바인딩할 수 있습니다. 외부에서 허용하지 마세요. 기본 IP Filter 방화벽은 비활성입니다. DHCP용 UDP 68·546과 시스템 서비스의 동적 UDP 소켓이 열릴 수 있습니다. 로컬 전용 TCP 4999는 외부에 개방할 필요가 없습니다. Mold 보안 그룹이나 네트워크 ACL에서 필요한 트래픽만 허용하고 L2에서는 별도로 격리합니다.
- 초기화에 DHCP와 메타데이터 서버로의 통신 또는 ConfigDrive가 필요합니다. 호스트 시간 보정과 게스트 관리는 COM2를 사용하며 게스트에 관리용 TCP 포트를 추가하지 않습니다. 외부 NTP를 함께 활성화하지 마세요.
- **VM 상세 → 프로세스**에서 조회합니다. 종료·재시작은 관리 대상으로 등록한 프로세스에만 가능합니다. 테스트용 작업은 이미지에 넣지 않았습니다.

### 5. 루트 디스크 증설

VM을 백업하고 정지한 뒤 **스토리지 → 볼륨 → 해당 ROOT 볼륨 → 크기 변경**에서 더 큰 용량을 지정하고 VM을 시작합니다. 기본 단일 SATA 루트와 기존 SMI 구성을 유지하세요. 부팅 후 콘솔에서 zpool list rpool, df -h /, svcs -xv 명령으로 확인합니다. 파티션을 임의로 변경한 경우 자동 확장을 시도하지 마세요.

최초 초기화는 OS 전용 ABLESTACK Tools가 처리합니다. Linux용 cloud-init 설정을 그대로 사용하지 마세요.

### 부팅이 반복될 때

Oracle Solaris 10의 부팅 메뉴가 반복되면 설치 ISO가 분리됐는지 확인합니다. GRUB에서 기본 항목을 선택해 `e`를 누른 뒤 커널 행을 선택합니다. 다시 `e`를 누르고 기존 인수를 유지한 채 끝에 공백과 `-v`를 추가합니다. Enter로 돌아와 `b`를 눌러 이번 부팅의 메시지를 확인합니다.

시험에서는 `HAT: ptp not 0` 패닉이 발생했습니다. vCPU 수나 메모리만 조정해도 같은 증상이 반복됐습니다. 이 경우에만 복구본을 확보하고 VM을 정지한 뒤 **가상머신 → 대상 VM → 설정**에서 CPU 관련 기존 값을 기록합니다. VM별 설정이 노출되지 않는 경우에는 관리자에게 이 VM의 설정만 변경하도록 요청합니다.

| VM 설정 | 시험한 값 |
| --- | --- |
| `guest.cpu.mode` | `custom` |
| `guest.cpu.model` | `Westmere` |

대상 호스트에서 지원되는 CPU 모델인지 확인한 뒤 시작합니다. 로그인 프롬프트가 나타나면 `id`, `uname -sr`, `df -k /`, `/usr/sbin/psrinfo -pv`로 확인합니다. 이 예시는 호스트의 공통 CPU 설정을 변경하지 않습니다. 문제가 지속되면 VM을 정지하고 변경 전 값으로 복원합니다.

## 배포 결과 검증 { #verify }

**검증 범위** — 호스트의 CPU를 그대로 전달한 시험 VM에서 부팅이 반복됐습니다. 1 vCPU와 메모리 8 GiB 설정을 유지하고 VM별 CPU 모델을 Westmere로 지정한 뒤, 콘솔에서 solaris 계정으로 로그인해 SunOS 5.10과 ZFS 루트를 확인했습니다. 이 설정은 시험한 CPU 조합에 한정합니다. Mold에서 프로세스 목록을 확인하지 못했습니다. 게스트 도구와 해당 OS에 대한 호스트 지원 범위를 확인한 후 재검증해야 합니다.

이 문서의 제작 절차는 해당 이미지의 제작 기록을 기준으로 정리했습니다. 위 결과는 보관한 파일의 무결성을 확인하고 Mold에서 재현한 범위입니다. 설치 원본부터의 신규 제작과 모든 인수 시험을 완료했다는 의미는 아닙니다.

### 등록 상태 확인

Mold에서 등록한 템플릿의 OS 유형과 준비 상태를 파일의 제작 기록과 대조합니다.


![Solaris 10 1/13 템플릿의 KVM 매핑과 준비 상태](../../assets/images/practice/golden/t32.png){ .gui-screen loading=lazy }


### 배포 설정과 결과 확인

가상머신 상세 화면에서 템플릿과 OS 유형을 확인합니다. 펌웨어와 게스트 장치가 제작 기준과 다른 경우에는 입력값과 호스트 지원 범위를 먼저 점검합니다.


![Solaris 10 1/13 배포 대상 템플릿과 OS 유형](../../assets/images/practice/golden/vm32.png){ .gui-screen loading=lazy }


![Solaris 10 1/13 최초 배포 VM의 Mold 상태](../../assets/images/practice/golden/state32.png){ .gui-screen loading=lazy }


![Solaris 10 1/13 에이전트 갱신 후 재배포 상태](../../assets/images/practice/golden/retry32.png){ .gui-screen loading=lazy }


![Solaris 10의 GRUB 부팅 메뉴](../../assets/images/practice/golden/current32.png){ .gui-screen loading=lazy }


![상세 부팅에서 확인한 HAT 커널 패닉](../../assets/images/practice/golden/verb62.png){ .gui-screen loading=lazy }


![콘솔에서 로그인 계정과 커널 버전, 루트 파일시스템을 확인한 결과](../../assets/images/practice/golden/cpu32.png){ .gui-screen loading=lazy }


### 운영 승인 전 확인

[공통 검증표](../02-4.md#acceptance)에 따라 콘솔 로그인과 네트워크를 나누어 확인합니다. 사용권이 허용하는 별도 VM에서 키와 시스템 식별자의 독립성, 시간 동기화, 게스트 도구, 디스크 확장과 재부팅 후 데이터 보존 여부를 확인합니다. 지원하지 않는 항목은 사유와 함께 기록합니다.

[골든 이미지 관리로 돌아가기](../02-4.md) · [Mold 템플릿 관리](../../admin-guide/mold/mold-admin-guide-image-template.md)
