# FreeBSD 14.5 골든 이미지 { .gui-guide }

설치 대상에 맞는 펌웨어와 디스크 버스를 먼저 확인합니다. 최초 부팅에서 콘솔 계정과 SSH 공개 키가 적용되는지 각각 확인합니다. 이미 승인된 QCOW2를 받았다면 [배포 및 최초 접속](#deploy)으로 이동합니다.

[Europa 게스트 호환성에서 장치와 Mold 기능 확인하기](../../releaseNote/guest-compatibility.md#bsd)

## 시작 전 확인

Mold에서 **FreeBSD 14 (64-bit)** 유형을 선택할 수 있는지 확인합니다. 해당 항목이 없으면 [공통 준비 절차](../02-4.md#compatibility)에 따라 OS 목록과 KVM 매핑을 확인합니다. 이름이 비슷한 다른 유형으로 대체하면 펌웨어나 장치 구성이 달라질 수 있습니다.

아래 값은 이 예시 리비전의 식별 정보입니다. 직접 제작한 파일은 별도로 해시를 계산하고 전용 기록을 보관합니다.

| 확인 대상 | 기준값 |
| --- | --- |
| QCOW2 파일 | `ABLESTACK-FreeBSD-14.5-x86_64-20261227-r1.qcow2` |
| QCOW2 SHA-256 | `1b5274cd06af48aa47b7689d263df35903e5633e91f084fce78b4b93b54cd39a` |
| ABLESTACK Tools 제작 ISO | `ABLESTACK-Tools-freebsd-process-333-f5dd3da.iso` |
| Tools ISO SHA-256 | `48eff2bda88f642cf57841a2bdd088f95f427d3fec1cb21743a7868c817989f8` |

Mold **이미지 → ISO**에서 위 매체를 먼저 확인합니다. [Tools v0.11.1 배포 파일](https://github.com/ablecloud-team/ablestack-qemu-exec-tools/releases/tag/v0.11.1)은 같은 버전에서도 교체될 수 있습니다. 기록한 빌드가 없으면 동일한 해시의 보관본을 찾습니다. 새 빌드로 바꿀 때는 해당 릴리즈의 `SHA256SUMS`와 호스트 패키지 호환성을 확인하고 새 리비전으로 시험합니다.

## 제작 절차 { #build }

!!! warning "제작 VM 전용 작업"
    [전용 VM 준비와 일반화 전 점검](../02-4.md#seal)을 먼저 확인합니다. 일반화로 계정과 키가 초기화되므로 업무 VM에서 실행하지 않습니다. 캡처할 VM은 종료 후 자동으로 다시 시작하지 않도록 설정합니다.

이 절차는 빈 제작 VM에서만 실행합니다. 기존 서버에 적용하면 로컬 계정과 SSH 호스트 키가 삭제됩니다. 운영 계정이나 개인정보를 넣지 않은 전용 VM을 사용하세요.

### 1. 원본과 통합 ISO 준비

1. [FreeBSD 공식 원본](https://download.freebsd.org/releases/VM-IMAGES/14.5-RELEASE/amd64/Latest/)에서 `FreeBSD-14.5-RELEASE-amd64-BASIC-CLOUDINIT-ufs.qcow2.xz`를 내려받습니다. 같은 배포 디렉터리의 공식 체크섬을 확인합니다. 이 원본의 SHA-256은 `a2a8cd84cd59077225a0e75ead852e8a08fe26f9ab251a96d5a4fd4fe1db4454`입니다. 다른 빌드라면 새 공식 값과 파티션 구성을 다시 확인합니다. `xz -dk 파일명.qcow2.xz`로 압축을 풉니다.
2. 위 매체 정보와 일치하는 freebsd 통합 ISO를 준비합니다. Mold **이미지 → ISO**에 없다면 부팅 가능을 끄고 비공개로 등록합니다.
3. **이미지 → 템플릿 → 로컬에서 템플릿 업로드**를 선택합니다. 원본 QCOW2에 임시 이름을 지정하고 KVM, x86_64, FreeBSD 14 (64-bit), 비공개, SSH 키 사용을 선택합니다. 비밀번호 관리는 끕니다.

### 2. 제작 VM 시작

**컴퓨트 → 가상머신 → 가상머신 추가**에서 원본을 고릅니다. 2 vCPU, 4 GiB RAM, 루트 12 GiB, VirtIO SCSI, UEFI / Legacy를 선택합니다. 외부 접속이 차단된 전용 L2 ConfigDrive 네트워크와 제작용 키 쌍을 지정합니다. 원본은 nuageinit을 사용합니다. [배포 절차](#deploy)에서 설명한 방법으로 일회용 암호 해시를 만들고 아래 사용자 데이터에 넣습니다.


```yaml
#cloud-config
runcmd:
  - |
    pw usermod freebsd -H 0 <<'END'
    HASH_HERE
    END
```


**콘솔 보기**에서 freebsd로 로그인하고 `sudo -i`로 전환합니다. **가상머신 상세 → ISO 연결**에서 통합 ISO를 고릅니다. `camcontrol devlist`와 `fstyp /dev/cd0`, `fstyp /dev/cd1`으로 ConfigDrive와 Tools를 구분합니다. 장치 인식이 지연되면 ISO를 연결한 채 다시 부팅합니다. 아래 예제의 cd1을 실제 Tools 장치로 바꿉니다.


```sh
mkdir -p /media/able
mount -t cd9660 -o ro /dev/cd1 /media/able
cd /media/able
cat FAMILY
sha256sum -c SHA256SUMS
```


FAMILY가 freebsd이고 모든 파일이 일치할 때만 다음을 실행합니다.


```sh
sh ./install-freebsd.sh --golden-image
cd /
umount /media/able
service qemu-guest-agent status
sysrc cloudinit_enable nuageinit_enable ablestack_growufs_enable
sshd -T | grep -iE '^(permitrootlogin|passwordauthentication|kbdinteractiveauthentication) '
gpart show da0
```


cloudinit과 ablestack_growufs는 YES, nuageinit은 NO, SSH 세 옵션은 모두 no여야 합니다. da0의 마지막 파티션이 5번 freebsd-ufs인지 확인합니다. 루트 뒤에 별도 파티션을 만들지 않습니다. 시간 보정은 최신 Mold 관리 서버와 호스트의 보정 서비스를 함께 사용합니다. 별도 NTP 데몬이나 작업용 프로세스 설정을 넣지 않습니다.

### 3. 최초 부팅용으로 정리

**ISO 분리** 후 콘솔의 관리자 셸에서 다음 작업을 수행합니다. 제작 VM의 호스트명이 남아 있으면 /etc/hosts에서도 제작용 별칭만 제거합니다. 최초 부팅 자격 정보를 다시 생성하도록 정리합니다. 명령 중 오류가 나면 템플릿을 만들기 전에 원인을 해결하세요.


```sh
export PATH=/sbin:/bin:/usr/sbin:/usr/bin:/usr/local/sbin:/usr/local/bin
build_host=$(hostname)
awk -v h="$build_host" '{for(i=2;i<=NF;i++)if($i==h)$i="";print}' /etc/hosts >/etc/hosts.golden && cat /etc/hosts.golden >/etc/hosts && rm /etc/hosts.golden
sysrc -x hostname || :
rm -f /etc/rc.conf.d/hostname
sysrc ifconfig_DEFAULT=DHCP
cloud-init clean --logs --seed
pw userdel freebsd -r
pw usermod root -w no
rm -f /usr/local/etc/sudoers.d/90-cloud-init-users /etc/ssh/ssh_host_* /etc/hostid
rm -f /var/db/dhclient.leases.* /var/run/ablestack-boot-id /root/.history /root/.sh_history
rm -rf /var/cache/nuageinit /var/lib/cloud /var/db/cloud
rm -f /var/log/nuageinit.log
touch /firstboot
echo '# DHCP or ConfigDrive provides DNS' >/etc/resolv.conf
chmod 644 /etc/resolv.conf
sync
shutdown -p now
```


### 4. 템플릿과 재사용 파일 만들기

제작 VM을 다시 시작하지 않습니다. Mold에서 **스토리지 → 볼륨**으로 이동해 제작 VM의 ROOT 볼륨을 선택하고 **템플릿 생성**을 실행합니다. FreeBSD 14 (64-bit), KVM, 비공개, SSH 키 사용, 추출 가능을 지정하고 비밀번호 관리는 끕니다. 템플릿 준비 후 **이미지 → 템플릿 → 해당 템플릿 → 다운로드**에서 QCOW2를 받습니다.

`qemu-img check 파일명.qcow2`와 `qemu-img info 파일명.qcow2`로 오류와 외부 backing file이 없는지 확인하고 `sha256sum 파일명.qcow2 >파일명.qcow2.sha256`으로 해시를 만듭니다. 새 임시 이름으로 다운로드 파일을 재등록해 [배포 절차](#deploy)의 최초 사용 절차를 따릅니다. 새 VM에서 주소, DNS, 로그인, 호스트 시간 보정, 프로세스 관리와 루트 확장 동작을 확인한 뒤 확정본만 보관합니다.

## 배포 및 최초 접속 { #deploy }

**첫 로그인은 freebsd 계정으로 합니다.** SSH에는 VM 생성 시 선택한 키 쌍의 개인 키가 필요합니다. 콘솔에는 아래에서 직접 지정한 암호를 사용합니다. 공통 초기 암호는 없습니다. 이미 템플릿이 있으면 2단계로 이동하세요.

### 1. Mold에 등록

1. 이 폴더에서 PowerShell을 열고 아래 명령으로 파일을 확인합니다. 결과가 True일 때만 업로드합니다.


```powershell
$f = '.\ABLESTACK-FreeBSD-14.5-x86_64-20261227-r1.qcow2'
(Get-FileHash $f -Algorithm SHA256).Hash -eq ((Get-Content "$f.sha256" -First 1) -split '\s+')[0]
```


2. Mold에서 사용할 계정과 프로젝트를 선택하고 **이미지 → 템플릿 → 로컬에서 템플릿 업로드**에서 `ABLESTACK-FreeBSD-14.5-x86_64-20261227-r1.qcow2`을 선택합니다. 버튼이 없으면 Mold가 접근할 수 있는 임시 저장소를 준비하고 **URL로 템플릿 등록**을 사용합니다.
3. 존과 이름을 지정하고 **KVM**, **x86_64**, **QCOW2**, **FreeBSD 14 (64-bit)**를 선택합니다. **SSH 키 사용**을 켜고 비밀번호 관리, 공개, 추천은 끕니다. 운영체제 항목이 없으면 FreeBSD 매핑이 포함된 Mold를 먼저 설치합니다.
4. **확인** 후 해당 존에서 다운로드 완료 상태인지 확인합니다. URL을 사용했다면 임시 공유를 닫습니다.

### 2. 키와 콘솔 암호 준비

**컴퓨트 → SSH 키 쌍 → SSH 키 쌍 생성**에서 이름을 지정합니다. 기존 키는 공개 키 한 줄만 붙여 넣습니다. 새로 만들 때는 공개 키 칸을 비우고 생성한 직후 **다운로드**로 개인 키를 저장합니다.

VM마다 다른 콘솔 암호를 준비합니다. Linux 또는 WSL에서 `openssl passwd -6`을 실행해 암호를 두 번 입력합니다. 출력된 `$6$`로 시작하는 해시 전체로 아래 HASH_HERE 두 곳을 교체합니다. 암호 원문과 SSH 개인 키를 사용자 데이터에 넣지 마세요.


```yaml
#cloud-config
ssh_pwauth: false
chpasswd:
  expire: false
  users:
    - name: freebsd
      password: 'HASH_HERE'
      type: hash
runcmd:
  - |
    pw usermod freebsd -H 0 <<'END'
    HASH_HERE
    END
```


### 3. 가상머신 생성

1. **컴퓨트 → 가상머신 → 가상머신 추가**에서 존과 위 템플릿을 선택합니다. 2 vCPU, 메모리 4 GiB 이상을 권장합니다. **UEFI / Legacy**를 선택합니다. 일반 UEFI 부팅이며 기본 펌웨어 키로 Secure Boot를 지원하지 않습니다. 루트는 **SCSI**, 최소 12 GiB입니다.
2. 호스트 이름을 제공하는 Mold 가상 라우터가 유일한 DHCP 서버인 네트워크를 선택합니다. 별도의 DHCP 서버가 응답하면 주소와 메타데이터가 잘못될 수 있습니다. 인터넷이 없는 격리 L2에서는 **ConfigDrive** 지원 네트워크를 선택합니다.
3. **SSH 키 쌍**에서 준비한 이름을 선택합니다. **사용자 데이터**에 위 YAML 전체를 첫 줄부터 입력하거나 동일한 내용을 등록한 사용자 데이터를 선택합니다. 이름과 네트워크를 다시 확인하고 생성합니다.
4. **콘솔 보기**에서 cloud-init 완료와 login 안내를 기다립니다. DHCP가 없는 L2에서는 부팅에 수 분이 걸릴 수 있습니다. 최초 접속 전에 VM을 다시 시작하지 마세요.

### 4. 로그인과 관리

- **콘솔**에서 login에 `freebsd`, Password에 해시를 만들 때 입력한 암호 원문을 입력합니다. 입력 중 암호는 표시되지 않습니다. `sudo -i`로 관리자 셸을 엽니다.
- **SSH**는 VM 상세의 NIC에서 IP를 확인한 뒤 PC에서 `ssh -i 개인키파일 freebsd@VM주소`를 실행합니다. Linux에서 개인 키 권한은 `chmod 600 개인키파일`로 제한합니다. 호스트 키 지문은 콘솔에서 `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub`로 확인합니다.
- **격리 L2**에 DHCP가 없으면 콘솔에서 `ifconfig -l`로 NIC 이름을 확인합니다. 관리자가 할당한 주소와 접두사로 `sudo sysrc ifconfig_vtnet0="inet 주소/접두사"`와 `sudo ifconfig vtnet0 inet 주소/접두사 up`을 실행합니다. 다른 서브넷과 통신할 때만 기본 경로와 DNS를 구성합니다.
- **방화벽**은 게스트에서 PF·IPFW·IPFilter를 기본 활성화하지 않습니다. 기본 수신 서비스는 SSH TCP 22(IPv4 및 IPv6)입니다. root 원격 로그인, SSH 암호 및 키보드 대화형 인증은 차단합니다. Mold 보안 그룹이나 네트워크 ACL은 필요한 관리망에서만 TCP 22를 허용합니다. QGA와 시각 보정에는 인바운드 포트가 필요 없습니다.
- **호스트 시간 동기화**는 FreeBSD 지원 Mold 관리 서버와 KVM 호스트의 시각 보정 서비스, 게스트 QGA가 필요합니다. VM별 설정 없이 자동 적용됩니다. 별도 NTP 데몬을 켜지 마세요. 초기 시차가 3.1초보다 크면 자동 보정이 중지되므로 관리자가 호스트와 게스트 시각을 먼저 확인합니다.
- **루트 확장**은 먼저 백업하고 **스토리지 → 볼륨 → 해당 ROOT 볼륨 → 크기 조정**에서 늘린 뒤 VM을 재부팅합니다. 콘솔에서 `df -h /`와 `gpart show da0`로 확인합니다. UFS 루트 뒤에 다른 파티션을 추가하지 마세요.
- **프로세스 관리**는 가상머신 상세의 프로세스 탭에서 새로고침합니다. 일반 프로세스는 조회 전용입니다. 게스트 관리자가 Tools ISO의 README.md에 따라 전용 비특권 포그라운드 서비스 하나를 등록하면 ablestack-worker가 표시된 행에서 종료, 강제 종료 및 서비스 재시작을 사용할 수 있습니다. 종료한 서비스는 콘솔에서 `sudo service ablestack_worker start`로 시작합니다.

## 배포 결과 검증 { #verify }

**검증 범위** — 비공개 템플릿을 배포해 게스트 에이전트에서 FreeBSD 버전을 확인했습니다. ConfigDrive를 사용하는 별도 VM에서 초기화가 끝난 후 freebsd로 콘솔에 로그인해 OS 버전과 루트 파일시스템을 확인했습니다. 원격 SSH는 별도로 시험해야 합니다. Mold에서 프로세스 목록을 확인하지 못했습니다. 게스트 도구와 해당 OS에 대한 호스트 지원 범위를 확인한 후 재검증해야 합니다.

이 문서의 제작 절차는 해당 이미지의 제작 기록을 기준으로 정리했습니다. 위 결과는 보관한 파일의 무결성을 확인하고 Mold에서 재현한 범위입니다. 설치 원본부터의 신규 제작과 모든 인수 시험을 완료했다는 의미는 아닙니다.

### 등록 상태 확인

Mold에서 등록한 템플릿의 OS 유형과 준비 상태를 파일의 제작 기록과 대조합니다.


![FreeBSD 14.5 템플릿의 KVM 매핑과 준비 상태](../../assets/images/practice/golden/t10.png){ .gui-screen loading=lazy }


### 배포 설정과 결과 확인

가상머신 상세 화면에서 템플릿과 OS 유형을 확인합니다. 펌웨어와 게스트 장치가 제작 기준과 다른 경우에는 입력값과 호스트 지원 범위를 먼저 점검합니다.


![FreeBSD 14.5 배포 대상 템플릿과 OS 유형](../../assets/images/practice/golden/vm10.png){ .gui-screen loading=lazy }


![FreeBSD 14.5 가상머신의 CPU 아키텍처와 부팅 옵션](../../assets/images/practice/golden/mode10.png){ .gui-screen loading=lazy }


![FreeBSD 14.5 최초 배포 VM의 Mold 상태](../../assets/images/practice/golden/state10.png){ .gui-screen loading=lazy }


![콘솔에서 로그인 계정과 커널 버전, 루트 파일시스템을 확인한 결과](../../assets/images/practice/golden/verified10.png){ .gui-screen loading=lazy }


### 운영 승인 전 확인

[공통 검증표](../02-4.md#acceptance)에 따라 콘솔 로그인과 네트워크를 나누어 확인합니다. 사용권이 허용하는 별도 VM에서 키와 시스템 식별자의 독립성, 시간 동기화, 게스트 도구, 디스크 확장과 재부팅 후 데이터 보존 여부를 확인합니다. 지원하지 않는 항목은 사유와 함께 기록합니다.

[골든 이미지 관리로 돌아가기](../02-4.md) · [Mold 템플릿 관리](../../admin-guide/mold/mold-admin-guide-image-template.md)
