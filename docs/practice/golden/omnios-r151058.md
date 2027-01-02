# OmniOS r151058 골든 이미지 { .gui-guide }

버전에 맞는 가상 장치와 부팅 방식을 먼저 확인합니다. VM에서 네트워크 설정과 시간 동기화를 확인한 뒤 배포 여부를 결정합니다. 이미 승인된 QCOW2를 받았다면 [배포 및 최초 접속](#deploy)으로 이동합니다.

[Europa 게스트 호환성에서 장치와 Mold 기능 확인하기](../../releaseNote/guest-compatibility.md#unix)

## 시작 전 확인

Mold에서 **OmniOS r151058 (64-bit)** 유형을 선택할 수 있는지 확인합니다. 해당 항목이 없으면 [공통 준비 절차](../02-4.md#compatibility)에 따라 OS 목록과 KVM 매핑을 확인합니다. 이름이 비슷한 다른 유형으로 대체하면 펌웨어나 장치 구성이 달라질 수 있습니다.

아래 값은 이 예시 리비전의 식별 정보입니다. 직접 제작한 파일은 별도로 해시를 계산하고 전용 기록을 보관합니다.

| 확인 대상 | 기준값 |
| --- | --- |
| QCOW2 파일 | `ABLESTACK-OmniOS-r151058-x86_64-20261227-r3.qcow2` |
| QCOW2 SHA-256 | `3194c34686a5469b1e99fc290291c7775c2e351b017165966628df71c944e239` |
| ABLESTACK Tools 제작 ISO | `ABLESTACK-Tools-omnios-process-344-519f637.iso` |
| Tools ISO SHA-256 | `50a2368fc95eabd854435bb5db228a077c1a032e8d030dc65dd51b6d36b4dc7d` |

Mold **이미지 → ISO**에서 위 매체를 먼저 확인합니다. [Tools v0.11.1 배포 파일](https://github.com/ablecloud-team/ablestack-qemu-exec-tools/releases/tag/v0.11.1)은 같은 버전에서도 교체될 수 있습니다. 기록한 빌드가 없으면 동일한 해시의 보관본을 찾습니다. 새 빌드로 바꿀 때는 해당 릴리즈의 `SHA256SUMS`와 호스트 패키지 호환성을 확인하고 새 리비전으로 시험합니다.

## 제작 절차 { #build }

!!! warning "제작 VM 전용 작업"
    [전용 VM 준비와 일반화 전 점검](../02-4.md#seal)을 먼저 확인합니다. 일반화로 계정과 키가 초기화되므로 업무 VM에서 실행하지 않습니다. 캡처할 VM은 종료 후 자동으로 다시 시작하지 않도록 설정합니다.

### 1. 원본과 임시 VM

1. [OmniOS 공식 이미지](https://downloads.omnios.org/media/r151058/omnios-r151058.cloud.vmdk)와 [체크섬](https://downloads.omnios.org/media/r151058/omnios-r151058.cloud.vmdk.sha256)을 받습니다. 이 문서의 원본 SHA-256은 `33950fb13741acde2d5c4c3606ac1160a279a096c7e6bdfbb6ca17e39ec0aa91`입니다. 배포처에서 같은 명칭의 파일을 교체했다면 변경점을 확인한 후 작업하세요.
2. 작업 PC에서 원본을 복사한 뒤 `qemu-img convert -f vmdk -O qcow2 omnios-r151058.cloud.vmdk base.qcow2`와 `qemu-img check base.qcow2`를 실행합니다.
3. [배포 절차](#deploy)의 템플릿 업로드 절차를 따라 base.qcow2를 비공개 임시 템플릿으로 등록합니다. Mold에서 이 템플릿으로 UEFI Legacy, SCSI, VirtIO NIC를 사용하는 작업 VM을 만듭니다. DHCP와 ConfigDrive를 제공하는 신뢰할 수 있는 작업망을 선택하고 일회용 SSH 키를 지정합니다. 원본은 직렬 콘솔을 사용하므로 SSH로 로그인합니다.
4. `ssh -i 작업키 omnios@작업VM주소`로 접속한 뒤 `sudo -i`를 실행합니다. `uname -v`와 `cat /etc/os-release`로 원본을 확인합니다.

### 2. 게스트 도구

Mold에서 작업 VM의 **ISO 연결**을 선택해 ABLESTACK Tools의 OmniOS 통합 ISO를 연결합니다. `iostat -En`과 `ls /dev/dsk`에서 CD 장치를 찾습니다. 아래 예시는 두 번째 컨트롤러의 CD입니다. 환경에 따라 장치명을 바꿉니다.


```sh
mkdir -p /mnt/tools
mount -F hsfs -o ro /dev/dsk/c2t5d0s2 /mnt/tools || mount -F hsfs -o ro /dev/dsk/c2t5d0p0 /mnt/tools
cd /mnt/tools
sha256sum -c SHA256SUMS
/bin/sh ./install-omnios.sh
cd /
umount /mnt/tools
eject /dev/dsk/c2t5d0s2
svcs -p ablestack-agent
```


마운트에 사용한 장치명으로 eject를 실행해 HAL의 매체 잠금을 풀고, 에이전트가 online이면 Mold에서 Tools ISO를 분리합니다. COM2를 다른 서비스가 점유하면 안 됩니다. 프로세스 제어용 작업 서비스는 기본 비활성 상태로 둡니다.

### 3. 초기화와 네트워크 설정

아래 파일을 root 소유로 작성합니다. 일반망에서 DHCP가 알려 준 Mold 메타데이터를 cloud-init의 NoCloud 입력으로 전달합니다. ConfigDrive가 이미 발견된 경우 그 데이터를 사용합니다. 신뢰하는 DHCP만 있는 망을 사용하세요.


```sh
mkdir -p /usr/local/libexec
cat >/usr/local/libexec/mold-seed <<'PYTHON'
#!/usr/bin/python3 -I
"""Supply a NoCloud network seed from the Mold DHCP metadata endpoint."""
import http.client, ipaddress, json, os, pathlib, re, subprocess, tempfile, time
from pathlib import Path
os.umask(0o077)
root=Path('/var/lib/cloud')
dest=root/'seed/nocloud-net'
def get(ip,key,optional=False):
    c=http.client.HTTPConnection(ip,timeout=3)
    try:
        c.request('GET','/latest/'+key)
        r=c.getresponse()
        if optional and r.status==404:return b''
        if r.status!=200:raise ValueError(key)
        data=r.read(1048577)
        if len(data)>1048576:raise ValueError(key)
        return data
    finally:c.close()
if not (root/'instance/obj.pkl').exists() and not dest.exists():
    deadline=time.monotonic()+150
    while time.monotonic() < deadline:
        try:
            ip=str(ipaddress.IPv4Address(subprocess.check_output(['/sbin/dhcpinfo','ServerID'],timeout=2).decode().strip()))
            name=get(ip,'meta-data/local-hostname').decode().strip()
            if not re.fullmatch('[A-Za-z0-9][A-Za-z0-9.-]{0,251}',name):raise ValueError()
            ident=get(ip,'meta-data/instance-id',True).decode().strip() or name
            keys=get(ip,'meta-data/public-keys',True).decode().strip().splitlines()
            doc={'instance-id':ident,'local-hostname':name,'public-keys':keys,'dsmode':'net'}
            data=get(ip,'user-data',True)
            dest.parent.mkdir(parents=True,exist_ok=True)
            d=Path(tempfile.mkdtemp(dir=dest.parent))
            (d/'meta-data').write_text(json.dumps(doc))
            (d/'user-data').write_bytes(data)
            d.rename(dest)
            if subprocess.call(["/usr/bin/cloud-init","init","--local"]):
                raise SystemExit(1)
            break
        except (ValueError,OSError,subprocess.TimeoutExpired,subprocess.CalledProcessError,http.client.HTTPException):
            time.sleep(1)
os.execv('/usr/bin/cloud-init',['cloud-init','init'])
PYTHON
set -eu
export PATH=/usr/bin:/usr/sbin:/sbin
mkdir -p /usr/local/libexec
chmod 555 /usr/local/libexec/mold-seed
svccfg -s cloud-init:init setprop start/exec = astring: /usr/local/libexec/mold-seed
svcadm refresh cloud-init:init
svcprop -p start/exec cloud-init:init
if [ -f /boot/conf.d/serial ];then mv /boot/conf.d/serial /root/serial.original;fi
if [ -f /boot/config ];then mv /boot/config /root/config.original;fi
printf 'console="text"\nos_console="text"\n' >/boot/conf.d/display
gsed -i 's#cloud_dir: /var/run/cloud-init/#cloud_dir: /var/lib/cloud/#' /etc/cloud/cloud.cfg
mkdir -p /var/lib/cloud
chmod 700 /var/lib/cloud
cat >/etc/cloud/cloud.cfg.d/90-mold.cfg <<'CFG'
datasource_list: [ ConfigDrive, NoCloud, None ]
ssh_deletekeys: false
ssh_pwauth: false
CFG
gsed -i '1iPermitRootLogin no\nPasswordAuthentication no\nKbdInteractiveAuthentication no' /etc/ssh/sshd_config
/usr/sbin/sshd -t
/usr/sbin/sshd -T | grep -iE 'permitrootlogin|passwordauthentication|kbdinteractive'
bootadm update-archive
set -eu
cat >/etc/ipf/ipf.conf <<'RULE'
pass in quick on lo0 all
pass in quick proto tcp from any to any port = 22 flags S/SA keep state
pass in quick proto udp from any port = 67 to any port = 68
pass in quick proto icmp from any to any
block in all
pass out quick proto tcp from any to any flags S/SA keep state
pass out quick proto udp from any to any keep state
pass out all
RULE
ipf -n -f /etc/ipf/ipf.conf
svccfg -s ipfilter:default setprop firewall_config_default/policy = astring: custom
svcadm refresh ipfilter
svcadm enable -s ipfilter
ipfstat -io

```


새 SSH 세션에서 키 로그인이 되는지 확인합니다. 이 방화벽 설정은 신규 이미지 전용이며 기존 서비스가 있는 VM의 규칙을 덮어쓰지 마세요.

### 4. 봉인 및 템플릿 저장

아래 절차는 작업 VM의 로그인 키와 초기화 상태를 지우고 종료합니다. 개인 파일과 셸 이력, 테스트용 파일이 남지 않았는지 먼저 확인합니다. 작업 키 외에 별도의 암호를 설정했다면 `passwd -N omnios`로 지웁니다. 작업 VM은 봉인 후 다시 부팅하지 마세요.


```sh
set -eu
export PATH=/usr/bin:/usr/sbin:/sbin
test "$(svcs -Ho state ablestack-agent)" = online
test "$(svcs -Ho state ipfilter)" = online
test "$(svcs -Ho state ablestack-worker)" = disabled
test "$(svcprop -p start/exec cloud-init:init)" = /usr/local/libexec/mold-seed
/usr/sbin/sshd -t
test ! -e /usr/local/etc/ablestack-worker.json
passwd -s omnios
passwd -N root
passwd -s root
svcadm disable -st application/ablestack-agent
cloud-init clean --logs --seed
rm -f /etc/ssh/ssh_host_* /etc/hostid /etc/dhcp/*.dhc /etc/dhcp/iaid
rm -f /home/omnios/.ssh/authorized_keys /root/.ssh/authorized_keys /root/.bash_history /home/omnios/.bash_history
rm -rf /var/lib/cloud/* /var/run/cloud-init/*
echo omnios >/etc/nodename
vi /etc/inet/hosts   # 작업 호스트 이름을 omnios로 변경
for f in /var/adm/{messages,wtmpx,lastlog} /var/svc/log/system-cloud-init:*.log /var/log/{cloud-init,cloud-init-output,authlog}.log;do if test -f "$f";then : >"$f";fi;done
bootadm update-archive
sync
echo SEALED
/usr/sbin/shutdown -y -g 0 -i 5

```


Mold에서 작업 VM이 정지한 것을 확인한 뒤 **스토리지 → 볼륨 → 작업 VM의 ROOT 볼륨 → 템플릿 생성**을 선택합니다. OS와 SSH 키 사용, 공개 여부는 [배포 절차](#deploy) 기준으로 지정합니다. 다운로드 허용을 켜고 Ready가 되면 **이미지 → 템플릿 → 다운로드**로 QCOW2를 저장합니다. `qemu-img check`로 파일을 검사하고 SHA-256 파일을 새로 생성합니다. 새 템플릿으로 첫 로그인과 재부팅을 확인한 뒤 임시 자원을 정리합니다.

## 배포 및 최초 접속 { #deploy }

로그인 계정은 `omnios`입니다. 콘솔에는 아래에서 정한 암호를, SSH에는 VM별 개인 키를 사용합니다. 공통 암호는 없습니다. 첫 부팅 때 콘솔 암호를 빠뜨리면 SSH 장애 시 로그인할 수 없습니다. 이미 등록한 템플릿이라면 2단계부터 시작합니다.

### 1. Mold에 템플릿 등록

1. 이 폴더에서 PowerShell을 열어 파일이 온전한지 확인합니다. 결과가 True일 때만 진행합니다.


```powershell
$f = '.\ABLESTACK-OmniOS-r151058-x86_64-20261227-r3.qcow2'
(Get-FileHash $f -Algorithm SHA256).Hash -eq ((Get-Content "$f.sha256" -First 1) -split '\s+')[0]
```


2. Mold의 **이미지 → 템플릿 → 로컬에서 템플릿 업로드**에서 QCOW2 파일을 선택합니다. 로컬 업로드가 없으면 관리 서버가 접근할 수 있는 임시 다운로드 주소를 준비하고 **URL로 템플릿 등록**을 사용합니다.
3. 존을 선택하고 KVM, x86_64, QCOW2, **OmniOS r151058 (64-bit)**를 지정합니다. SSH 키 사용을 켜고 비밀번호 관리, 공개, 추천은 끕니다. 해당 OS와 ISA QGA를 지원하는 Mold가 필요합니다.
4. 등록한 존에서 Ready가 표시될 때까지 기다립니다.

### 2. 최초 로그인 준비

1. **컴퓨트 → SSH 키 쌍**에서 개인 키를 보유한 공개 키를 등록하거나 키 쌍을 만들고 개인 키를 안전한 곳에 저장합니다.

2. 콘솔 전용 암호를 VM별로 다르게 정합니다. 신뢰할 수 있는 PC에서 아래 명령을 실행해 암호를 두 번 입력하고 출력된 `$6$` 해시 전체를 복사합니다. 개인 키와 암호 원문은 Mold에 입력하지 않습니다.


```sh
openssl passwd -6
```


3. **컴퓨트 → 사용자 데이터**에서 다음 YAML을 등록하거나, VM 생성 화면의 사용자 데이터 입력란에 붙여 넣습니다. HASH_HERE만 교체하고 따옴표와 들여쓰기를 유지합니다. 해시도 노출되지 않도록 접근 권한을 제한합니다.


```yaml
#cloud-config
chpasswd:
  expire: false
  users:
    - name: omnios
      password: 'HASH_HERE'
      type: hash
```


### 3. VM 생성

1. **컴퓨트 → 가상머신 → 가상머신 추가**에서 존과 등록한 템플릿을 선택합니다. CPU 2개, 메모리 3 GiB 이상을 권장합니다. UEFI, Legacy 모드(Secure Boot 끔), SCSI 루트 디스크, VirtIO NIC를 사용합니다. 호스트에는 일반 UEFI 펌웨어(OVMF_CODE.fd)와 OmniOS 지원 Mold 에이전트가 필요합니다. COM2는 게스트 에이전트 전용입니다.
2. 일반망은 신뢰하는 Mold 가상 라우터가 DHCP와 사용자 데이터를 제공하는 네트워크를 선택합니다. 격리 L2는 ConfigDrive 지원 오퍼링을 선택합니다. 외부 DHCP 서버가 먼저 응답하는 망은 피하세요.
3. SSH 키 쌍과 준비한 사용자 데이터를 모두 지정하고 생성합니다. 비밀번호 재설정 기능으로 콘솔 암호를 설정할 수 없습니다. 초기화가 끝날 때까지 재시작하거나 ConfigDrive를 분리하지 마세요.

### 4. 첫 로그인

- Mold에서 해당 VM을 열고 **콘솔 보기**를 누릅니다. 로그인 프롬프트에 `omnios`, Password에 해시 생성 시 정한 **원래 암호**를 입력합니다. 암호는 화면에 표시되지 않습니다. `sudo -i`로 관리자 셸에 들어갑니다. 공통 암호나 root 직접 로그인은 제공하지 않습니다.
- SSH는 `ssh -i 개인키파일 omnios@VM주소`로 접속합니다. 최초 접속 때 콘솔의 `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub` 결과와 서버 지문을 비교합니다.
- 주소가 없는 L2에서는 콘솔에서 `dladm show-phys`와 `ipadm show-addr`로 실제 연결된 NIC를 찾습니다. 예를 들어 vioif1이 연결되었다면 IP 인터페이스가 없을 때만 `sudo ipadm create-if vioif1`을 실행하고 `sudo ipadm create-addr -T static -a 192.0.2.10/24 vioif1/primary`로 주소를 설정합니다. 예제 NIC 이름과 주소는 실제 값으로 바꾸세요. 다른 망과 통신하려면 기본 경로와 DNS도 설정하세요.

- SSH가 안 되면 콘솔에서 `cloud-init status --long`, `ipadm show-addr`, `svcs -xv`를 확인합니다. 첫 부팅 데이터에서 암호나 키를 누락했다면 데이터를 수정한 후 새 VM을 만드세요.

### 5. 운영 설정

- IPFilter 방화벽은 외부 IPv4 인바운드에서 SSH(TCP 22), DHCP 응답(UDP 67 → 68), ICMP 및 허용된 세션의 응답을 통과시킵니다. 나머지 신규 인바운드는 차단합니다. 루프백과 아웃바운드는 허용합니다. 외부 IPv6는 기본으로 구성하지 않습니다. IPv6를 추가하기 전에 별도 정책을 설정하세요. Mold 네트워크 정책에서도 관리 원본의 TCP 22를 허용해야 합니다.
- 나중에 Tools ISO를 연결했다면 사용 후 게스트 안에서 먼저 마운트를 해제하고 `sudo eject /dev/dsk/c2t5d0s2`를 실행한 다음 Mold **ISO 분리**를 선택하세요. 장치명은 `iostat -En`에서 확인한 실제 DVD 장치로 변경합니다.
- 시간 보정은 지원하는 Mold의 KVM 호스트에서 자동 적용됩니다. 외부 NTP 서비스를 중복으로 켜지 마세요. `svcs -p ablestack-agent`로 에이전트를 확인합니다.
- Mold **프로세스** 탭에서 목록을 조회합니다. 제어는 관리 대상으로 등록한 전용 작업 프로세스로 제한됩니다. SMF로 관리하는 작업은 종료 후 다시 실행될 수 있습니다.
- 루트 확장은 백업 후 VM을 정지하고 **스토리지 → 볼륨 → 해당 ROOT 볼륨 → 크기 변경**에서 더 큰 용량을 지정합니다. 다시 시작한 뒤 `zpool list rpool`과 `df -h /`로 확인합니다. 축소는 지원하지 않습니다.

## 배포 결과 검증 { #verify }

**검증 범위** — KVM 에이전트의 게스트별 가상 장치 구성을 갱신한 뒤 새 VM을 배포해 Mold에서 실행 중 상태를 확인했습니다. 최초 기동 실패는 Q35에서 지원하지 않는 IDE 장치 구성으로 발생했습니다. ConfigDrive에 VM별 초기 설정을 전달하고 콘솔에서 로그인과 커널 버전, 루트 파일시스템을 확인했습니다. Mold에서 프로세스 목록을 확인하지 못했습니다. 게스트 도구와 해당 OS에 대한 호스트 지원 범위를 확인한 후 재검증해야 합니다.

이 문서의 제작 절차는 해당 이미지의 제작 기록을 기준으로 정리했습니다. 위 결과는 보관한 파일의 무결성을 확인하고 Mold에서 재현한 범위입니다. 설치 원본부터의 신규 제작과 모든 인수 시험을 완료했다는 의미는 아닙니다.

### 등록 상태 확인

Mold에서 등록한 템플릿의 OS 유형과 준비 상태를 파일의 제작 기록과 대조합니다.


![OmniOS r151058 템플릿의 KVM 매핑과 준비 상태](../../assets/images/practice/golden/t15.png){ .gui-screen loading=lazy }


### 배포 설정과 결과 확인

가상머신 상세 화면에서 템플릿과 OS 유형을 확인합니다. 펌웨어와 게스트 장치가 제작 기준과 다른 경우에는 입력값과 호스트 지원 범위를 먼저 점검합니다.


![OmniOS r151058 배포 대상 템플릿과 OS 유형](../../assets/images/practice/golden/vm15.png){ .gui-screen loading=lazy }


![OmniOS r151058 가상머신의 CPU 아키텍처와 부팅 옵션](../../assets/images/practice/golden/mode15.png){ .gui-screen loading=lazy }


![OmniOS r151058 최초 배포 VM의 Mold 상태](../../assets/images/practice/golden/state15.png){ .gui-screen loading=lazy }


![OmniOS r151058 에이전트 갱신 후 재배포 상태](../../assets/images/practice/golden/retry15.png){ .gui-screen loading=lazy }


![콘솔에서 로그인 계정과 커널 버전, 루트 파일시스템을 확인한 결과](../../assets/images/practice/golden/verified15.png){ .gui-screen loading=lazy }


### 운영 승인 전 확인

[공통 검증표](../02-4.md#acceptance)에 따라 콘솔 로그인과 네트워크를 나누어 확인합니다. 사용권이 허용하는 별도 VM에서 키와 시스템 식별자의 독립성, 시간 동기화, 게스트 도구, 디스크 확장과 재부팅 후 데이터 보존 여부를 확인합니다. 지원하지 않는 항목은 사유와 함께 기록합니다.

[골든 이미지 관리로 돌아가기](../02-4.md) · [Mold 템플릿 관리](../../admin-guide/mold/mold-admin-guide-image-template.md)
