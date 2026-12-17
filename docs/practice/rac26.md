# 격리망과 공유 볼륨으로 Oracle RAC 26ai 준비하기 { .gui-guide }

**특화 실습 · 고급**　데이터베이스 클러스터

두 서버가 같은 데이터를 읽고 쓰도록 Mold에서 격리 네트워크 두 개와 공유 볼륨 한 개를 만듭니다. [PostgreSQL 복제 실습](08-6.md)에서는 노드별 디스크에 변경 내용을 복제했습니다. 여기서는 Oracle ASM이 두 VM에서 같은 디스크를 관리합니다.

!!! note "검증 범위"
    31번에서 Oracle Linux 9.9 두 대와 전용 격리망 두 개, 공유 RBD 한 개로 Oracle 26ai를 구성했습니다. 제공된 23.26.1 설치본에 별도 패치를 추가하지 않았습니다. 두 인스턴스에서 LABPDB를 읽기·쓰기 상태로 열고 한쪽에서 저장한 행을 다른 쪽에서 확인했습니다. 노드 장애 전환과 외부 클라이언트 재접속은 검증하지 않았습니다.

## 시작 전 확인

- 사용 권한이 있는 시험 환경과 전용 RBD 풀을 준비합니다. 이 실습은 두 VM의 디스크 공유와 통신을 확인합니다. 단일 디스크 그룹의 외부 중복성은 하부 저장소가 데이터를 보호한다는 전제에서 선택합니다.
- [Oracle 배포 페이지](https://www.oracle.com/database/technologies/oracle26ai-linux-downloads.html)에서 Grid와 Database의 Linux x86-64용 23.26.1 홈 ZIP을 준비합니다. [Linux 요구 사항](https://docs.oracle.com/en/database/oracle/oracle-database/26/cwlin/operating-system-requirements-for-x86-64-linux-platforms.html)을 확인합니다. 이 예제는 Oracle Linux 9.9에서 해당 설치본에 맞춰 RHCK 5.14를 선택했습니다.
- 관리자는 VM·네트워크·오퍼링과 공유 볼륨을 만들 수 있어야 합니다. 게스트에서는 관리자 계정으로 접속하고 사용자별 설치 명령은 지정된 계정에서 실행합니다. IP와 이름은 실습용입니다.

## 노드와 통신 경로 만들기

### 1. 서비스망 만들기

네트워크 → 게스트 네트워크에서 **네트워크 추가**를 선택합니다. 같은 Zone에서 이름을 `rac-front`로 정하고 Source NAT가 있는 격리 오퍼링을 선택합니다. 게이트웨이 `10.84.40.1`, 넷마스크 `255.255.255.0`을 입력해 저장합니다. 이 망으로 관리자가 접속하고 클라이언트가 데이터베이스를 찾습니다.

![서비스망 등록 결과](../assets/images/practice/steps/rac-net.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

### 2. 노드 간 통신망 만들기

같은 화면에서 `rac-private`을 추가합니다. 게이트웨이는 `10.84.41.1`, 넷마스크는 `255.255.255.0`입니다. 이 망을 외부에 공개하지 않습니다. 서비스망에서만 설치에 필요한 DNS·NTP 및 패키지 저장소로의 송신을 허용합니다. SSH가 필요하면 관리 PC 한 곳에서만 각 VM의 22번으로 전달합니다.

![노드 간 통신망](../assets/images/practice/steps/rac-inter.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

### 3. IP 주소 정하기

VM을 생성하기 전에 다음 주소가 비어 있는지 확인하고 다른 VM에 배정되지 않도록 관리합니다. VIP와 SCAN 주소는 나중에 Clusterware가 올리므로 운영체제에서 NIC에 직접 추가하지 않습니다.

| 용도 | rac1 | rac2 |
| --- | --- | --- |
| 서비스망 ens3 | 10.84.40.13 | 10.84.40.12 |
| 전용망 ens4 | 10.84.41.13 | 10.84.41.12 |
| 서비스 VIP | 10.84.40.21 | 10.84.40.22 |

### 4. 두 VM 만들기

이미지 → ISO에서 Oracle Linux 9.9 DVD를 KVM용으로 등록합니다. 준비 상태를 확인한 뒤 컴퓨트 → 가상머신에서 ISO로 VM을 추가합니다. 각 VM에 vCPU 4개, 메모리 16 GiB, **개별** 부팅 디스크 120 GiB를 지정합니다. 서비스망을 기본 NIC로, 전용망을 두 번째 NIC로 지정하고 표의 주소를 입력합니다. 노드를 서로 다른 호스트에 배치한 뒤 상세 화면에서 호스트 이름을 비교합니다.

![새로 배치한 첫 번째 노드](../assets/images/practice/steps/rac-new.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

### 5. 각 노드에 Oracle Linux 설치하기

콘솔을 열고 설치 언어를 고릅니다. **소프트웨어 선택**에서 최소 설치를 선택합니다. **설치 목적지**에서는 120 GiB 디스크만 선택합니다. 여기서 공유 디스크를 초기화하지 않도록 ASM 디스크는 OS 설치 뒤에 연결합니다.

![최소 설치 선택](../assets/images/practice/steps/rac2-minimal.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

![부팅 디스크 선택](../assets/images/practice/steps/rac2-disk.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

관리 권한이 있는 사용자와 비밀번호를 설정하고 설치를 시작합니다. 완료 후 ISO를 분리하고 재부팅합니다. 두 VM에서 각각 로그인한 다음 호스트 이름을 `rac1.eu.lab`과 `rac2.eu.lab`으로 설정합니다.

![관리자 계정 설정 위치](../assets/images/practice/steps/rac2-user.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

### 6. 커널과 패키지 확인하기

두 노드에서 root로 다음을 실행합니다. 첫 줄에는 해당 노드의 이름을 넣습니다. `grubby` 출력에서 설치된 RHCK 5.14의 전체 경로를 확인합니다.

```bash
hostnamectl set-hostname rac2.eu.lab
dnf install -y oracle-ai-database-preinstall-26ai unzip dnsmasq bind-utils chrony openssh-clients
systemctl enable --now chronyd
grubby --info=ALL | grep '^kernel='
```

시험한 경로는 다음과 같습니다. 파일이 있는지 확인한 뒤 기본 커널을 바꾸고 재부팅합니다. 다시 로그인해 `uname -r`과 `chronyc tracking`으로 커널과 시간 동기화 상태를 확인합니다.

```bash
kernel=/boot/vmlinuz-5.14.0-741.20.1.el9_9.x86_64
test -f "$kernel" && grubby --set-default "$kernel" && systemctl reboot
```

![재부팅 후 커널과 사전 설치 패키지 확인](../assets/images/practice/steps/rac2-rhck.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

### 7. 전용망의 기본 경로 제거하기

두 노드에서 `ip -br addr`로 NIC와 IP를 대조합니다. 아래 예제의 장치 이름이 다르면 실제 이름으로 바꿉니다. 전용망으로 기본 트래픽이 나가지 않도록 설정합니다.

```bash
priv=$(nmcli -g GENERAL.CONNECTION device show ens4)
nmcli con mod "$priv" ipv4.never-default yes
nmcli device reapply ens4
ip route show default
```

![첫 번째 노드의 주소와 기본 경로](../assets/images/practice/steps/rac3-ip.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

![두 번째 노드의 주소와 기본 경로](../assets/images/practice/steps/rac2-ip.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

### 8. 두 노드에서 같은 이름 조회하기

격리망에 DNS가 없을 때는 각 VM의 루프백에서만 dnsmasq를 실행합니다. 두 노드에 다음 내용으로 `/etc/rac-lab.hosts`를 만듭니다. SCAN 이름 하나에 주소 세 개를 연결합니다.

```text
10.84.40.13 rac1.eu.lab rac1
10.84.40.12 rac2.eu.lab rac2
10.84.40.21 rac1-vip.eu.lab rac1-vip
10.84.40.22 rac2-vip.eu.lab rac2-vip
10.84.40.31 rac-scan.eu.lab
10.84.40.32 rac-scan.eu.lab
10.84.40.33 rac-scan.eu.lab
10.84.41.13 rac1-priv.eu.lab rac1-priv
10.84.41.12 rac2-priv.eu.lab rac2-priv
```

다음 내용을 `/etc/dnsmasq.d/eu-lab.conf`에 저장합니다. 실습 도메인 이외의 질의는 서비스망 라우터로 보냅니다.

```ini
listen-address=127.0.0.1
bind-dynamic
no-resolv
no-hosts
local=/eu.lab/
server=10.84.40.1
addn-hosts=/etc/rac-lab.hosts
```

구문 검사와 기동에 성공하면 서비스망의 DNS를 변경합니다. 새 셸에서는 7단계의 `priv` 변수를 다시 설정합니다. 두 노드 모두 SCAN 주소 세 개를 반환하고 각 호스트 이름이 서비스망 주소로 해석되어야 합니다.

```bash
dnsmasq --test && systemctl enable --now dnsmasq
front=$(nmcli -g GENERAL.CONNECTION device show ens3)
nmcli con mod "$front" ipv4.ignore-auto-dns yes ipv4.dns 127.0.0.1 ipv4.dns-search eu.lab
nmcli con mod "$priv" ipv4.ignore-auto-dns yes
nmcli device reapply ens4
nmcli device reapply ens3
getent ahostsv4 rac-scan.eu.lab | grep STREAM
getent hosts rac1 rac2
```

![SCAN 주소 세 개와 노드 이름 조회](../assets/images/practice/steps/rac2-names.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 공유 디스크 연결하기

### 9. 공유 볼륨 오퍼링 만들기

서비스 오퍼링 → 디스크 오퍼링 → **디스크 오퍼링 추가**를 엽니다. 고정 크기 64 GiB, 스토리지 유형 공유, 저장소 태그는 두 호스트에서 접근할 수 있는 RBD 풀의 태그로 지정합니다. 고급 설정에서 **공유 볼륨**을 켭니다. 실습에서는 RAW 형식, 사전 할당 끄기, 캐시 없음으로 만들었습니다. 저장 후 목록에서 생성한 이름을 확인합니다.

![공유 볼륨 사용 설정](../assets/images/practice/steps/rac-advanced.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

![RBD용 공유 오퍼링](../assets/images/practice/steps/rac-rbd.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

### 10. 원본과 참조를 각각 연결하기

스토리지 → 볼륨에서 **볼륨 추가**를 선택하고 위 오퍼링과 RBD 풀을 지정합니다. 새 볼륨을 rac1에 연결합니다. 원본의 작업 메뉴에서 공유 볼륨 참조를 만들고 다른 이름을 부여해 rac2에 연결합니다. 독립적인 볼륨 두 개를 만들면 각 노드에서 쓴 내용을 상대가 볼 수 없습니다.

![첫 번째 노드에 연결한 원본](../assets/images/practice/steps/rac-original.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

![두 번째 노드에 연결한 참조](../assets/images/practice/steps/rac-reference.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

Mold API로 진행하면 다음 순서입니다. [API 호출 방법](../api-guide/mold.md)에 따라 각 줄의 식별자를 실제 값으로 바꾸고 비동기 작업은 성공한 뒤 다음 줄로 넘어갑니다. 이미 화면에서 만들었다면 중복 실행하지 않습니다.

```text
createVolume name=rac-data zoneid=<ZONE> diskofferingid=<OFFERING> storageid=<RBD_POOL>
attachVolume id=<ORIGINAL> virtualmachineid=<RAC1>
createSharedVolumeReference id=<ORIGINAL> name=rac-data-ref
attachVolume id=<REFERENCE> virtualmachineid=<RAC2>
```

### 11. 두 노드의 디스크 일련번호 대조하기

각 노드에서 `lsblk -d -o NAME,SERIAL,SIZE,TYPE`으로 64 GiB 디스크를 찾습니다. 두 일련번호가 다르거나 파티션·기존 데이터가 보이면 중단합니다. 실습에서는 rac1의 sda와 rac2의 sdb가 같은 디스크였습니다. 두 노드 모두에서 파일 시스템 생성과 마운트를 생략하고 ASM에 디스크를 맡깁니다.

### 12. 설치 계정과 디렉터리 준비하기

두 노드에서 `id oracle`과 `getent group oinstall`로 사전 설치 패키지가 만든 계정을 확인합니다. 다음 명령은 그룹과 UID가 아직 할당되지 않은 새 VM에서 실행합니다. 기존 계정이 있다면 두 노드의 UID와 GID부터 대조합니다.

```bash
groupadd -g 54329 asmadmin
groupadd -g 54327 asmdba
groupadd -g 54328 asmoper
useradd -u 54322 -g oinstall -G asmadmin,asmdba,asmoper,dba grid
usermod -aG asmdba oracle
sed -n 's/^oracle[[:space:]]/grid /p' /etc/security/limits.d/*preinstall* > /etc/security/limits.d/grid-lab.conf
cat /etc/security/limits.d/grid-lab.conf
install -d -m 775 -o grid -g oinstall /u01 /u01/app /u01/app/oraInventory /u01/app/grid /u01/app/26 /u01/app/26/grid
install -d -m 775 -o oracle -g oinstall /u01/app/oracle /u01/app/oracle/product/26/dbhome_1
```

마지막으로 grid의 리소스 제한 파일에 oracle과 같은 항목이 생겼는지 확인합니다. 새 로그인 세션에서 `ulimit -a`로 적용값을 확인합니다.

### 13. 장치 경로 고정하기

각 노드에서 `dev`에 11단계에서 확인한 장치 경로를 넣습니다. 다음 명령으로 해당 장치의 전체 ID를 확인합니다.

```bash
dev=/dev/sdb
udevadm info --query=property --name="$dev" | grep '^ID_SERIAL='
```

두 노드의 ID가 같으면 다음 한 줄의 `실제_ID_SERIAL`을 출력값으로 바꾸고 `/etc/udev/rules.d/99-rac-data.rules`에 저장합니다. 이 구성에서 설치 검사가 요구한 장치 그룹은 OSDBA로 지정한 `asmdba`입니다.

```text
SUBSYSTEM=="block", ENV{ID_SERIAL}=="실제_ID_SERIAL", OWNER="grid", GROUP="asmdba", MODE="0660", SYMLINK+="oracleasm/lab-data01"
```

규칙을 다시 읽고 선택한 장치에만 적용합니다. 두 노드에서 경로와 권한이 일치해야 합니다.

```bash
udevadm control --reload-rules
udevadm trigger --action=change --name-match="$dev"
udevadm settle
ls -l /dev/oracleasm
ls -lL /dev/oracleasm
```

![rac1의 장치 경로와 일련번호](../assets/images/practice/steps/rac-serial3.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

![rac2의 장치 경로와 일련번호](../assets/images/practice/steps/rac-serial2.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 클러스터 설치 조건 확인하기

### 14. 설치본 확인 및 압축 풀기

설치를 시작할 rac2의 `/var/tmp/ol-lab`에 두 ZIP을 복사합니다. `sha256sum` 결과를 Oracle 배포 페이지와 대조합니다. 일치할 때만 다음과 같이 소유자를 나누어 풉니다. rac1의 설치 홈은 비워 둡니다.

```bash
cd /var/tmp/ol-lab
sha256sum LINUX.X64_2326100_*_home.zip
runuser -u grid -- unzip -q LINUX.X64_2326100_grid_home.zip -d /u01/app/26/grid
runuser -u oracle -- unzip -q LINUX.X64_2326100_db_home.zip -d /u01/app/oracle/product/26/dbhome_1
```

![두 설치 프로그램 위치 확인](../assets/images/practice/steps/rac2-homes.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

### 15. 노드 간 SSH와 메모리 확인하기

각 노드에서 grid와 oracle로 각각 로그인해 `umask 022`를 적용합니다. 시험 전용 키가 없는 계정에서는 `ssh-keygen -t rsa -b 3072`로 키를 만듭니다. 두 노드에서 같은 계정의 공개 키 두 개를 각자의 `~/.ssh/authorized_keys`에 한 줄씩 추가합니다. 공개 키 앞에 `from="10.84.40.12,10.84.40.13,10.84.41.12,10.84.41.13"`과 공백을 붙여 두 노드에서만 사용하도록 제한합니다. 개인 키는 복사하지 않습니다. 디렉터리 권한은 700, 파일 권한은 600으로 설정합니다. 첫 접속 때 콘솔에서 확인한 호스트 키 지문과 대조합니다.

```bash
ssh -o BatchMode=yes rac1 hostname
ssh -o BatchMode=yes rac2 hostname
free -h
swapon --show
```

두 명령 모두 비밀번호 입력 없이 상대 이름을 반환해야 합니다. 16 GiB 메모리의 시험 VM은 기존 스왑이 약 8 GiB여서 여유 공간을 확인한 후 아래와 같이 8 GiB를 추가했습니다. 파일이 이미 있으면 덮어쓰지 않습니다. 임시 스왑은 재부팅 뒤 다시 확인합니다.

```bash
test ! -e /var/tmp/lab.swap && (
  umask 077
  dd if=/dev/zero of=/var/tmp/lab.swap bs=1M count=8192 status=progress &&
  mkswap /var/tmp/lab.swap && swapon /var/tmp/lab.swap
)
```

### 16. 전용망과 클러스터 통신 검사하기

격리된 새 VM 두 대에서만 아래와 같이 전용망의 역방향 경로 검사를 완화하고 두 노드의 주소에서 오는 통신을 1시간 동안 허용합니다. 이 규칙은 시험용입니다. 설치 중 만료되면 노드 간 연결이 끊길 수 있으므로 남은 작업 시간을 확인합니다.

```bash
sysctl -w net.ipv4.conf.ens4.rp_filter=2
for ip in 10.84.40.{12,13,21,22,31,32,33} 10.84.41.{12,13}; do
  firewall-cmd --timeout=3600 --add-rich-rule="rule family=\"ipv4\" source address=\"$ip/32\" accept"
done
```

rac2에서 grid로 실행합니다. SSH, 노드 간 통신, 멀티캐스트와 브로드캐스트 검사가 모두 통과해야 합니다.

```bash
cd /u01/app/26/grid
./runcluvfy.sh stage -pre crsinst -n rac2,rac1 -verbose
```

![Oracle 클러스터 사전 검사 결과](../assets/images/practice/steps/rac-cvu.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## Grid Infrastructure 구성하기

### 17. 설치 항목 입력하기

rac2의 grid 계정으로 그래픽 세션에서 `/u01/app/26/grid/gridSetup.sh`를 실행합니다. 시험에서는 동일한 설치 프로그램의 무인 모드로 아래 값을 전달했습니다. 설치 마법사에서 새 클러스터 구성을 선택한 뒤 항목을 다음 순서로 입력합니다. 설치에 쓸 암호는 전용 보관소에서 관리하고 응답 파일이나 명령 이력에 남기지 않습니다.

| 항목 | 시험 입력값과 판단 기준 |
| --- | --- |
| 클러스터 | RAC, 이름 `eurac`, GNS 사용 안 함 |
| SCAN | 로컬 SCAN, `rac-scan.eu.lab`, 포트 1521 |
| 노드와 VIP | `rac2:rac2-vip`, `rac1:rac1-vip` 순서로 추가하고 SSH 연결 시험 |
| 인터페이스 | ens3은 Public, ens4는 ASM & Private. Public은 이 예제에서 내부 서비스망입니다. |
| 저장소 | Flex ASM, 검색 경로 `/dev/oracleasm/*`, 후보 `lab-data01` 한 개 |
| 디스크 그룹 | `DATA`, 외부 중복성, 할당 단위 4 MiB |
| 계정과 그룹 | SYSASM과 ASMSNMP 암호 입력. OSDBA는 asmdba, OSOPER는 asmoper, OSASM은 asmadmin |
| 경로 | Base는 `/u01/app/grid`, Inventory는 `/u01/app/oraInventory` |

### 18. 설치 검사와 관리자 스크립트 실행하기

설치 전 검사에서 필수 오류가 없을 때만 설치합니다. 스크립트를 실행하라는 안내가 나오면 두 노드에서 root로 첫 번째 명령을 완료합니다. 이어서 설치를 시작한 rac2에서 두 번째 명령을 실행하고 성공을 확인한 뒤 rac1에서 같은 명령을 실행합니다.

```bash
/u01/app/oraInventory/orainstRoot.sh
/u01/app/26/grid/root.sh
```

![첫 노드의 구성 성공과 투표 디스크](../assets/images/practice/steps/rac-root.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

### 19. 클러스터와 저장소 확인하기

설치 프로그램으로 돌아가 구성 도구와 사후 검사를 완료합니다. root로 다음 명령을 실행해 노드 두 개가 Active이고 각 노드의 세 서비스가 모두 online인지 확인합니다.

```bash
cd /u01/app/26/grid/bin
./olsnodes -s
./crsctl check cluster -all
./crsctl query css votedisk
```

![양쪽 노드의 클러스터 서비스](../assets/images/practice/steps/rac-live.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

rac2에서 grid로 다음을 실행합니다. DATA가 MOUNTED 상태이고 오프라인 디스크가 없어야 합니다. ASM 인스턴스와 SCAN 리스너의 실행 위치도 확인합니다.

```bash
export ORACLE_HOME=/u01/app/26/grid ORACLE_SID=+ASM1
export PATH=$ORACLE_HOME/bin:$PATH
asmcmd lsdg
srvctl status asm
srvctl status scan_listener
```

![ASM과 SCAN 리스너 상태](../assets/images/practice/steps/rac-asmstatus.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

두 노드에서 `ip -4 -br addr show dev ens4`로 Clusterware가 추가한 169.254 대역의 HAIP를 확인합니다. 격리된 시험 VM에서만 다음 예시의 주소를 두 노드에서 실제로 조회한 값으로 바꾸어 각각 허용합니다. 이 주소로 ASM과 인스턴스가 통신합니다. 시험 중에는 두 번째 인스턴스에서 ORA-12609가 발생했고, 주소를 허용한 뒤 ASM 연결과 마운트가 완료됐습니다.

```bash
for ip in 169.254.27.42 169.254.8.65; do
  firewall-cmd --timeout=3600 --add-rich-rule="rule family=\"ipv4\" source address=\"$ip/32\" accept"
done
```

![두 번째 노드에서 확인한 전용망의 HAIP 통신](../assets/images/practice/steps/rac-haip.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 데이터베이스 만들기

### 20. 두 노드에 데이터베이스 소프트웨어 설치하기

rac2에서 oracle 사용자로 로그인합니다. 아래 경로를 설정한 뒤 데이터베이스 설치 프로그램을 엽니다.

```bash
export ORACLE_BASE=/u01/app/oracle
export ORACLE_HOME=$ORACLE_BASE/product/26/dbhome_1
export PATH=$ORACLE_HOME/bin:$PATH
cd "$ORACLE_HOME"
./runInstaller
```

**소프트웨어만 설치**를 선택하고 RAC 구성에서 rac2와 rac1을 선택합니다. 시험에서는 Enterprise Edition을 사용했습니다. 설치 그룹은 OSDBA에 dba, OSOPER에 oper, OSBACKUPDBA에 backupdba, OSDGDBA에 dgdba, OSKMDBA에 kmdba, OSRACDBA에 racdba를 지정합니다.

필수 검사 결과를 확인합니다. 이번 시험에서는 HugePages 미설정과 커널의 시간 소스가 kvm-clock인 점이 선택 항목 경고로 표시됐습니다. 운영 서버는 부하와 시간 동기화 정책에 맞춰 검토합니다. 관리자 스크립트 안내가 나타나면 두 노드에서 root로 `/u01/app/oracle/product/26/dbhome_1/root.sh`를 실행하고 설치를 완료합니다.

![Grid 구성과 데이터베이스 소프트웨어 설치 결과](../assets/images/practice/steps/rac-dbinstall.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

### 21. 공유 디스크 그룹에 데이터베이스 생성하기

rac2에서 20단계의 oracle 환경 변수를 유지한 채 다음 명령을 실행합니다. 이 명령은 두 노드에 인스턴스를 하나씩 배치하고 DATA에 공통 데이터 파일을 만듭니다. 요청에 따라 SYS, SYSTEM, PDBADMIN 암호를 입력합니다. 이미 같은 이름의 데이터베이스가 있으면 실행하지 않습니다.

```bash
dbca -silent -createDatabase -templateName General_Purpose.dbc \
  -gdbName EURACDB.eu.lab -sid EURACDB -databaseConfigType RAC \
  -nodelist rac2,rac1 -numberOfPDBs 1 -pdbName LABPDB \
  -storageType ASM -datafileDestination +DATA -characterSet AL32UTF8 \
  -memoryMgmtType AUTO_SGA -totalMemory 4096 -emConfiguration NONE
```

![데이터베이스 생성 완료](../assets/images/practice/steps/rac-created.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

### 22. 인스턴스와 PDB 상태 확인하기

생성 완료 후 rac2에서 oracle로 `srvctl status database -db EURACDB`를 실행합니다. 출력에 나온 인스턴스와 노드 이름을 각각 기록합니다. 실습에서는 설치를 시작한 rac2가 EURACDB1이고 rac1이 EURACDB2입니다.

20단계의 환경 변수를 적용한 뒤 rac2에서 다음을 실행합니다.

```bash
export ORACLE_SID=EURACDB1
sqlplus / as sysdba
```

SQL 프롬프트에서 두 인스턴스가 모두 OPEN인지, 각 인스턴스가 LABPDB를 READ WRITE로 열었는지 확인합니다.

```sql
select instance_name, host_name, status from gv$instance order by inst_id;
select inst_id, name, open_mode from gv$pdbs
where name='LABPDB' order by inst_id;
```

![두 인스턴스와 LABPDB 상태](../assets/images/practice/steps/rac-instances.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

### 23. 첫 인스턴스에서 시험 데이터 저장하기

방금 연 SQL 세션을 유지합니다. 전용 시험 PDB에서만 다음 명령을 실행합니다. EU_CHECK가 이미 있으면 새 이름을 정한 뒤 이후 명령에도 같은 이름을 사용합니다.

```sql
alter session set container=LABPDB;
create user eu_check no authentication quota 5M on users;
create table eu_check.lab_proof (
  id number primary key, writer varchar2(16)
) tablespace users;
insert into eu_check.lab_proof
  values (1,sys_context('USERENV','INSTANCE_NAME'));
commit;
```

![첫 번째 인스턴스의 저장 결과](../assets/images/practice/steps/rac-write.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

### 24. 다른 노드에서 같은 행 읽기

rac1에 oracle로 로그인합니다. 20단계의 환경 변수를 적용하고 `export ORACLE_SID=EURACDB2`를 실행합니다. `sqlplus / as sysdba`로 새 세션을 연 뒤 같은 PDB를 선택합니다.

```sql
alter session set container=LABPDB;
column reader format a16
select id, writer, sys_context('USERENV','INSTANCE_NAME') reader
from eu_check.lab_proof;
```

![두 번째 인스턴스에서 확인한 작성자와 조회자](../assets/images/practice/steps/rac-read.png){ .imgCenter .imgBorder .gui-screen loading=lazy }

## 결과 확인

ID 1의 WRITER가 EURACDB1이고 READER가 EURACDB2이면 서로 다른 인스턴스에서 같은 행을 저장하고 조회한 것입니다. 인스턴스 이름이 같으면 두 세션이 연결된 호스트와 ORACLE_SID를 다시 확인합니다.

## 예상과 다를 때

- `PRVG-11138` 또는 `PRVG-11352`가 나타나면 두 NIC의 경로와 양방향 방화벽을 확인한 뒤 16단계를 다시 실행합니다. 시험에서는 개별 UDP 패킷이 전달돼도 Oracle 검사가 실패한 적이 있습니다.
- `PRVF-9992`가 나타나면 두 노드의 장치 권한과 OSDBA 그룹을 비교합니다. `PRVF-7611`이 나오면 설치 사용자의 새 로그인 셸에서 `umask`가 0022인지 확인합니다.
- PDB가 한쪽에서만 열려 있으면 CDB 루트에서 `gv$pdbs` 결과를 대조합니다. 연결할 인스턴스가 맞는지 확인한 다음 관리자가 열기 상태를 조정합니다. 같은 데이터베이스를 다시 만들지 않습니다.

## 실습 자원 정리

1. 전용 시험 스키마만 지우려면 LABPDB에서 `show con_name`으로 대상을 확인합니다. 이번에 만든 스키마에 시험 표 하나만 있는지 확인한 뒤 `drop table eu_check.lab_proof purge;`, `drop user eu_check;`를 순서대로 실행합니다. 양쪽 SQL 세션에서 `exit`로 나옵니다.
2. 실습 환경 전체를 폐기할 때는 oracle로 `srvctl stop database -db EURACDB`를 실행합니다. `srvctl status database -db EURACDB`에서 두 인스턴스가 모두 중지됐는지 확인합니다.
3. root로 `/u01/app/26/grid/bin/crsctl stop cluster -all`을 실행합니다. 클러스터 정지를 확인한 뒤 Mold에서 두 VM을 순서대로 중지합니다.
4. 스토리지 → 볼륨에서 참조를 먼저 분리하고 원본을 분리합니다. 원본과 참조의 ID를 대조해 참조부터 삭제합니다. 실습 VM과 개별 루트 디스크, 전용 네트워크의 전달 규칙과 격리망을 정리합니다. 다른 VM이 사용하는 ISO와 오퍼링은 유지합니다.
