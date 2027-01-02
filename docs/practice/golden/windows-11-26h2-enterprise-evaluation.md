# Windows 11 26H2 Enterprise 평가판 골든 이미지 { .gui-guide }

평가판에서 VirtIO 드라이버와 Cloudbase-Init을 준비하고 Sysprep으로 일반화합니다. 사용 조건을 확인한 뒤 허용된 비공개 시험에만 사용합니다. 이미 승인된 QCOW2를 받았다면 [배포 및 최초 접속](#deploy)으로 이동합니다.

[Europa 게스트 호환성에서 장치와 Mold 기능 확인하기](../../releaseNote/guest-compatibility.md#windows)

## 시작 전 확인

Mold에서 **Windows 11 (64-bit)** 유형을 선택할 수 있는지 확인합니다. 해당 항목이 없으면 [공통 준비 절차](../02-4.md#compatibility)에 따라 OS 목록과 KVM 매핑을 확인합니다. 이름이 비슷한 다른 유형으로 대체하면 펌웨어나 장치 구성이 달라질 수 있습니다.

아래 값은 이 예시 리비전의 식별 정보입니다. 직접 제작한 파일은 별도로 해시를 계산하고 전용 기록을 보관합니다.

| 확인 대상 | 기준값 |
| --- | --- |
| 설치 매체 예시 | `windows-11-enterprise-x64-en-US-eval.iso` |
| 설치 매체 SHA-256 | `bc3f24086ebadc94489066b5ad78089e2cf5c3491e90e790bb81a2b199c10e38` |
| QCOW2 파일 | `ABLESTACK-Windows11-Enterprise-26H2-Eval-x86_64-20261225-r4.qcow2` |
| QCOW2 SHA-256 | `0a0d07e913ca5f6bc573c5ab03a2b441cc14606f084646ee8124e7e4c34ebf3e` |
| ABLESTACK Tools 제작 ISO | `ABLESTACK-Tools-windows-process-314-2f3ddfb.iso` |
| Tools ISO SHA-256 | `1c9aed49990f0c7ef384edfa8ca66f2b1cb52d292d6d20baefeba4fa61fa494d` |

Mold **이미지 → ISO**에서 위 매체를 먼저 확인합니다. [Tools v0.11.1 배포 파일](https://github.com/ablecloud-team/ablestack-qemu-exec-tools/releases/tag/v0.11.1)은 같은 버전에서도 교체될 수 있습니다. 기록한 빌드가 없으면 동일한 해시의 보관본을 찾습니다. 새 빌드로 바꿀 때는 해당 릴리즈의 `SHA256SUMS`와 호스트 패키지 호환성을 확인하고 새 리비전으로 시험합니다.

## 제작 절차 { #build }

!!! warning "제작 VM 전용 작업"
    [전용 VM 준비와 일반화 전 점검](../02-4.md#seal)을 먼저 확인합니다. 일반화로 계정과 키가 초기화되므로 업무 VM에서 실행하지 않습니다. 캡처할 VM은 종료 후 자동으로 다시 시작하지 않도록 설정합니다.

### 1. 설치 원본과 VM 준비

1. Microsoft 평가 센터에서 Windows 11 x64 평가판 ISO를 받습니다. 동의한 평가 조건에 따라 비공개 시험용으로만 사용합니다. 90일 평가판이며 인터넷 활성화가 필요합니다.
2. **이미지 → ISO → ISO 등록**에서 원본, 서명된 virtio-win 드라이버 ISO와 Windows용 통합 ABLESTACK Tools ISO를 준비합니다.
3. **컴퓨트 → 가상머신 → 가상머신 추가**에서 ISO 설치, Windows 11, 4 vCPU, 8 GiB 이상, SCSI ROOT 64 GiB, UEFI Secure, vTPM 2.0을 지정합니다. **콘솔 보기**에서 영문 Enterprise 26H2 Evaluation을 선택합니다.
4. 디스크가 보이지 않으면 드라이버 ISO를 연결하고 Load driver에서 vioscsi → w11 → amd64의 서명된 드라이버를 선택합니다. 원본을 다시 연결합니다. 새 빈 디스크에 GPT, EFI, MSR, 마지막 NTFS C 드라이브 순으로 구성합니다. 뒤에 복구 파티션을 두지 않는 구성은 별도 복구 매체가 필요합니다. 기존 데이터 디스크를 삭제하지 마세요.

설치 시 SCSI 드라이버는 Fedora virtio-win 0.1.302의 vioscsi 폴더에서 선택합니다. ABLESTACK Tools는 설치한 운영체제 안에서 별도로 실행합니다.

### 2. 게스트 구성

설치 프로그램이 빈 디스크에서 파티션을 만들지 못하면 설치 콘솔에서 Shift+F10을 눌러 WinPE 명령 창을 엽니다. diskpart의 list disk와 list volume으로 대상과 매체 문자를 먼저 확인합니다. 다음은 빈 디스크 0, 원본 D:, 드라이버 E:, Enterprise Evaluation 인덱스 1인 경우입니다. DISM /Get-WimInfo /WimFile:D:\sources\install.wim으로 에디션을 확인하고 실제 값에 맞게 바꿉니다.


```cmd
diskpart
select disk 0
convert gpt
create partition efi size=300
format quick fs=fat32
assign letter=S
create partition msr size=16
create partition primary
format quick fs=ntfs
assign letter=W
exit
dism /Apply-Image /ImageFile:D:\sources\install.wim /Index:1 /ApplyDir:W:\
dism /Image:W:\ /Add-Driver /Driver:E:\vioscsi\w11\amd64\vioscsi.inf
bcdboot W:\Windows /s S: /f UEFI
```


설치 매체를 분리하고 ROOT로 부팅합니다. 제작 중 자동 암호화를 막기 위한 관리자 명령은 다음과 같습니다. 사용 VM에서 암호화가 필요하면 배포 후 VM별 복구 키를 별도로 보관하세요.


```cmd
reg add HKLM\SYSTEM\CurrentControlSet\Control\BitLocker /v PreventDeviceEncryption /t REG_DWORD /d 1 /f
manage-bde -off C:
manage-bde -status C:
```


1. 콘솔에서 임시 로컬 관리자를 만들어 로그인합니다. 장치 암호화가 시작되면 제작용 빈 VM에서만 아래 명령을 사용해 복호화하고, 완료될 때까지 기다립니다. 업데이트와 재부팅을 마친 뒤 Tools ISO를 연결해 install.bat를 관리자 권한으로 실행합니다. 3010이면 재부팅합니다. 장치 관리자에서 SCSI, NetKVM, Balloon, VirtIO Serial을 확인합니다.
2. 관리자 PowerShell에서 Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0 을 실행합니다. Set-Service sshd -StartupType Automatic 과 Start-Service sshd 로 시작합니다. Windows Defender에서 기본 SSH 전체 허용 규칙을 끄고 TCP 22를 LocalSubnet에만 허용합니다. [배포 절차](#deploy)의 WinRM, RDP, SMB 범위와 대조합니다.
3. 서명된 Cloudbase-Init 1.1.8 x64 MSI를 LocalSystem 서비스로 설치하고 사용자 이름은 cloudadmin, 그룹은 Administrators로 지정합니다. 설치 종료 시 자동 Sysprep은 선택하지 않습니다. conf 폴더의 cloudbase-init.conf에서 metadata_services에 ConfigDriveService와 CloudStack를 등록합니다. SetHostNamePlugin, CreateUserPlugin, SetUserSSHPublicKeysPlugin, ExtendVolumesPlugin, UserDataPlugin을 해당 버전의 전체 클래스 경로로 지정합니다. C:\ProgramData\ssh\sshd_config에서 Match Group administrators의 AuthorizedKeysFile을 .ssh/authorized_keys로 지정해 사용자별 키 경로와 맞춥니다. PasswordAuthentication no와 PubkeyAuthentication yes를 전역 설정에 반영합니다. sshd -t로 문법을 검사한 뒤 Restart-Service sshd를 실행합니다. 사용자 데이터에 포함된 키나 암호를 템플릿에 넣지 않습니다.
설치된 서비스 계정을 Get-CimInstance Win32_Service -Filter "Name='cloudbase-init'"로 확인합니다. StartName이 LocalSystem과 다르면 관리자 권한으로 다음을 실행합니다. 기존 조직 계정에는 적용하지 마세요.


```powershell
Stop-Service cloudbase-init -Force
sc.exe config cloudbase-init obj= LocalSystem
if ((Get-CimInstance Win32_Service -Filter "Name='cloudbase-init'").StartName -ne 'LocalSystem') { throw '서비스 계정 확인 필요' }
```


설치 프로그램이 별도로 만든 cloudbase-init 로컬 관리자만 확인해 해당 계정과 프로필을 삭제합니다. cloudadmin은 배포 시 생성하므로 미리 만들지 않습니다.

4. ExtendVolumesPlugin은 최초 배포에 사용합니다. 이후 증설에는 관리자 PowerShell에서 다음 시작 작업을 등록합니다. C 뒤에 파티션이 있으면 먼저 제작 레이아웃을 수정합니다.


```powershell
$cmd = '$s=Get-PartitionSupportedSize -DriveLetter C; if ($s.SizeMax -gt (Get-Partition -DriveLetter C).Size) {Resize-Partition -DriveLetter C -Size $s.SizeMax}'
$a = New-ScheduledTaskAction -Execute 'powershell.exe' -Argument ('-NoProfile -Command "' + $cmd + '"')
Register-ScheduledTask -TaskName 'ABLESTACK-ExtendC' -Action $a -Trigger (New-ScheduledTaskTrigger -AtStartup) -User SYSTEM -RunLevel Highest -Force
Confirm-SecureBootUEFI
Get-Service QEMU-GA,sshd,cloudbase-init
```


### 3. 필수 호스트 시간 정책과 일반화

Mold 관리 서버와 KVM 호스트에 자동 동기화 기능이 설치된 환경에서 제작합니다. Windows 11 운영체제 유형으로 생성하면 자동 등록됩니다. VM별 정책이나 특정 호스트 주소를 이미지에 저장하지 않습니다. Set-TimeZone -Id "Korea Standard Time"으로 시간대를 지정합니다. 독립 실행형 평가 VM의 관리자 PowerShell에서 Set-ItemProperty HKLM:\SYSTEM\CurrentControlSet\Services\W32Time\Parameters -Name Type -Value NoSync 를 실행한 후 Restart-Service W32Time 을 실행합니다. 도메인 시간 정책과 충돌하지 않도록 구성하고 주기 보정 작동을 확인합니다. 단독으로 호스트 정책을 제공할 수 없는 환경에서는 배포를 보류합니다.

내장 Administrator의 임시 암호를 새로 설정하고 해당 계정으로 전환한 후 이전 임시 사용자와 프로필을 삭제합니다. 내장 계정 암호를 임의 값으로 교체하고 계정을 비활성화한 상태에서 현재 세션을 유지하세요. Fully Decrypted를 확인합니다. 제작용 키, 응답 파일 내 암호, 인증 정보와 로그를 제거합니다. 자동 로그인 설정과 제작 계정 암호가 남지 않도록 정리합니다. ISO를 분리하고 관리자 대화형 콘솔에서 Sysprep을 실행합니다. SYSTEM 작업으로 실행하지 마세요. Cloudbase-Init 설치 경로와 응답 파일을 확인하고 specialize 단계에서 초기화 서비스가 중복 재부팅하지 않도록 합니다.


```powershell
$ErrorActionPreference='Stop'
$dir='C:\Program Files\Cloudbase Solutions\Cloudbase-Init\conf'
Stop-Service cloudbase-init -Force
Set-Service cloudbase-init -StartupType Manual
New-Item -Type Directory -Force C:\Windows\Setup\Scripts | Out-Null
@'
[DEFAULT]
username=cloudadmin
groups=Administrators
inject_user_password=false
first_logon_behaviour=no
metadata_services=cloudbaseinit.metadata.services.configdrive.ConfigDriveService,cloudbaseinit.metadata.services.cloudstack.CloudStack
plugins=cloudbaseinit.plugins.common.sethostname.SetHostNamePlugin,cloudbaseinit.plugins.windows.createuser.CreateUserPlugin,cloudbaseinit.plugins.common.sshpublickeys.SetUserSSHPublicKeysPlugin,cloudbaseinit.plugins.windows.extendvolumes.ExtendVolumesPlugin,cloudbaseinit.plugins.common.userdata.UserDataPlugin
allow_reboot=false
stop_service_on_exit=true
verbose=true
debug=false
log_dir=C:\Program Files\Cloudbase Solutions\Cloudbase-Init\log
log_file=cloudbase-init.log
retry_count=15
retry_count_interval=3

check_latest_version=false
bsdtar_path=C:\Program Files\Cloudbase Solutions\Cloudbase-Init\bin\bsdtar.exe
mtools_path=C:\Program Files\Cloudbase Solutions\Cloudbase-Init\bin\
config_drive_cdrom=true
'@ | Set-Content -Encoding Ascii "$dir\cloudbase-init.conf"
@'
[DEFAULT]
username=cloudadmin
groups=Administrators
inject_user_password=false
first_logon_behaviour=no
metadata_services=cloudbaseinit.metadata.services.configdrive.ConfigDriveService,cloudbaseinit.metadata.services.cloudstack.CloudStack
plugins=cloudbaseinit.plugins.common.sethostname.SetHostNamePlugin,cloudbaseinit.plugins.windows.extendvolumes.ExtendVolumesPlugin
allow_reboot=false
stop_service_on_exit=false
verbose=true
debug=false
log_dir=C:\Program Files\Cloudbase Solutions\Cloudbase-Init\log
log_file=cloudbase-init-unattend.log
retry_count=15
retry_count_interval=3

check_latest_version=false
bsdtar_path=C:\Program Files\Cloudbase Solutions\Cloudbase-Init\bin\bsdtar.exe
mtools_path=C:\Program Files\Cloudbase Solutions\Cloudbase-Init\bin\
config_drive_cdrom=true
'@ | Set-Content -Encoding Ascii "$dir\cloudbase-init-unattend.conf"
@'
<?xml version='1.0' encoding='utf-8'?>
<unattend xmlns="urn:schemas-microsoft-com:unattend">
  <settings pass="generalize">
    <component name="Microsoft-Windows-PnpSysprep" processorArchitecture="amd64" publicKeyToken="31bf3856ad364e35" language="neutral" versionScope="nonSxS" xmlns:wcm="http://schemas.microsoft.com/WMIConfig/2002/State" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
      <PersistAllDeviceInstalls>true</PersistAllDeviceInstalls>
    </component>
  </settings>
  <settings pass="oobeSystem">
    <component name="Microsoft-Windows-Shell-Setup" processorArchitecture="amd64" publicKeyToken="31bf3856ad364e35" language="neutral" versionScope="nonSxS" xmlns:wcm="http://schemas.microsoft.com/WMIConfig/2002/State">
      <TimeZone>Korea Standard Time</TimeZone><OOBE>
        <HideOnlineAccountScreens>true</HideOnlineAccountScreens><HideWirelessSetupInOOBE>true</HideWirelessSetupInOOBE><HideEULAPage>true</HideEULAPage>
        <NetworkLocation>Work</NetworkLocation>
        <ProtectYourPC>1</ProtectYourPC>


      </OOBE>
    </component>
  </settings>
  <settings pass="specialize">
    <component name="Microsoft-Windows-Deployment" processorArchitecture="amd64" publicKeyToken="31bf3856ad364e35" language="neutral" versionScope="nonSxS" xmlns:wcm="http://schemas.microsoft.com/WMIConfig/2002/State" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
      <RunSynchronous>
        <RunSynchronousCommand wcm:action="add"><Order>1</Order><Path>reg.exe add HKLM\SYSTEM\CurrentControlSet\Services\W32Time\Parameters /v Type /t REG_SZ /d NoSync /f</Path></RunSynchronousCommand>
        <RunSynchronousCommand wcm:action="add">
          <Order>2</Order>
          <Path>cmd.exe /c ""C:\Program Files\Cloudbase Solutions\Cloudbase-Init\Python\Scripts\cloudbase-init.exe" --config-file "C:\Program Files\Cloudbase Solutions\Cloudbase-Init\conf\cloudbase-init-unattend.conf" &amp;&amp; exit 1 || exit 2"</Path>
          <Description>Run Cloudbase-Init to set the hostname</Description>
          <WillReboot>OnRequest</WillReboot>
        </RunSynchronousCommand>
      <RunSynchronousCommand wcm:action="add"><Order>3</Order><Path>sc.exe config cloudbase-init start= auto</Path><Description>Enable guest initialization for subsequent boots</Description></RunSynchronousCommand></RunSynchronous>
    </component>
  </settings>
</unattend>
'@ | Set-Content -Encoding Ascii "C:\Windows\Temp\Gold.xml"
@'
$ErrorActionPreference='Stop'
$log='C:\Program Files\Cloudbase Solutions\Cloudbase-Init\log\cloudbase-init-unattend.log'
$line=Select-String -LiteralPath $log -Pattern ' INFO cloudbaseinit\.utils\.hostname \[-\] Setting hostname: ([A-Za-z][A-Za-z0-9-]{0,14})\s*$' | Select-Object -Last 1
if(!$line){return}
$name=$line.Matches[0].Groups[1].Value
$cs=Get-CimInstance Win32_ComputerSystem
if($cs.PartOfDomain){return}
if(!$cs.UserName -or $cs.UserName -like '*\defaultuser0'){return}
if($name -ne $cs.Name){Rename-Computer -NewName $name -Force}
Unregister-ScheduledTask -TaskName 'ABLESTACK-FirstName' -Confirm:$false
'@ | Set-Content -Encoding Ascii 'C:\Windows\Setup\Scripts\ABLESTACK-Name.ps1'
@'
$ErrorActionPreference='Stop'
$key='HKLM:\SYSTEM\CurrentControlSet\Services\W32Time\Parameters'
if((Get-ItemProperty $key).Type -ne 'NoSync'){throw 'Verify W32Time source'}
sc.exe triggerinfo W32Time delete
Set-Service W32Time -StartupType Automatic
Start-Service W32Time
w32tm.exe /config /update
w32tm.exe /query /source
$action=New-ScheduledTaskAction -Execute 'powershell.exe' -Argument '-NoProfile -NonInteractive -ExecutionPolicy Bypass -File C:\Windows\Setup\Scripts\ABLESTACK-Name.ps1'
$trigger=New-ScheduledTaskTrigger -AtLogOn
$trigger.Delay='PT20S'
Register-ScheduledTask -TaskName 'ABLESTACK-FirstName' -User SYSTEM -RunLevel Highest -Action $action -Trigger $trigger -Force
Get-Command ConvertTo-Json,Get-CimInstance,Get-Process,Get-Acl | ForEach-Object {
 & "$env:SystemRoot\Microsoft.NET\Framework64\v4.0.30319\ngen.exe" install $_.ImplementingType.Assembly.Location /NoLogo
}
'@ | Set-Content -Encoding Ascii 'C:\Windows\Setup\Scripts\ABLESTACK-First.ps1'
@'
@echo off
icacls "%SystemRoot%\Setup\Scripts\ABLESTACK-*.ps1" /setowner *S-1-5-18 || exit /b 1
icacls "%SystemRoot%\Setup\Scripts\ABLESTACK-*.ps1" /reset || exit /b 1
w32tm /config /syncfromflags:NO /update
powershell.exe -NoProfile -NonInteractive -Command "& 'C:\Windows\Microsoft.NET\Framework64\v4.0.30319\ngen.exe' install ([System.Management.Automation.PSObject].Assembly.Location) /NoLogo" >C:\Windows\Temp\ABLESTACK-NGen.log 2>&1
powershell.exe -NoProfile -NonInteractive -ExecutionPolicy Bypass -File C:\Windows\Setup\Scripts\ABLESTACK-First.ps1 >C:\Windows\Temp\ABLESTACK-First.log 2>&1
sc.exe config cloudbase-init start= auto
sc.exe start cloudbase-init
exit /b 0
'@ | Set-Content -Encoding Ascii "C:\Windows\Setup\Scripts\SetupComplete.cmd"
Stop-Service sshd -Force
Remove-Item C:\ProgramData\ssh\ssh_host_* -Force -ErrorAction SilentlyContinue
reagentc /disable
& "$env:windir\System32\Sysprep\Sysprep.exe" /generalize /oobe /shutdown /unattend:C:\Windows\Temp\Gold.xml
```


Windows 첫 설정이 임의의 PC 이름을 지정할 수 있습니다. ABLESTACK-First.ps1은 첫 로그인 작업을 등록합니다. ABLESTACK-Name.ps1은 로그인 20초 후에 Cloudbase-Init 초기화 로그에서 유효한 VM 이름을 읽고 다음 재부팅에 적용합니다. Windows Time의 트리거 시작을 자동 시작으로 변경하고 NoSync 상태에서 서비스를 시작합니다. SetupComplete.cmd는 첫 설정을 마칠 때 Windows의 NGen으로 PowerShell 어셈블리를 미리 컴파일합니다. 처리 완료 전에는 프로세스 관리 요청을 기다리세요. 작업 로그는 C:\Windows\Temp\ABLESTACK-NGen.log에 기록됩니다.

정상 종료되지 않으면 Panther 로그를 확인하고 캡처를 중단합니다.

평가판을 재일반화하는 과정에서 라이선스 오류가 발생하면 해당 사본은 캡처하지 마세요. 수동 제작은 Microsoft 공식 평가판 원본에서 시작하고, 이미 일반화된 QCOW2를 그대로 사용하는 경우 [배포 절차](#deploy)를 따르세요.

### 4. Mold에서 캡처하고 보관하기

1. 종료한 제작 VM을 다시 켜지 말고 **스토리지 → 볼륨 → 해당 ROOT → 템플릿 생성**을 엽니다. 이름에 OS·버전·아키텍처·날짜·리비전을 넣습니다. KVM 매핑과 SSH 키 사용을 확인하고 비공개로 만듭니다. 다운로드 권한은 제작자에게만 허용합니다.
2. **이미지 → 템플릿 → 생성한 이름**에서 준비 완료 후 다운로드합니다. VM에 연결된 차등 디스크 대신 독립 QCOW2를 보관합니다. PowerShell에서 Get-FileHash -Algorithm SHA256 파일경로 로 해시를 계산하고 같은 이름의 .sha256 파일에 기록합니다.
3. [배포 절차](#deploy)대로 다운로드본을 다시 비공개 등록합니다. 서로 다른 키로 새 VM 두 대를 만들어 최초 로그인, SSH 중단 시 콘솔, 사용자 데이터, 프로세스 관리, Secure Boot, SCSI ROOT 확장과 재부팅 후 데이터 유지를 확인합니다. 일반망과 격리 L2 ConfigDrive를 모두 사용합니다.
4. 폐기 가능한 복제본에서 같은 호스트와 QEMU 프로세스를 유지하고 외부 NTP 없이 게스트 시각에 양방향 오차를 차례로 줍니다. 매번 자동 회복과 이후 안정 상태를 확인합니다. 호스트 시각은 바꾸지 않습니다. 결과는 해당 리비전의 검증 기록에 남깁니다.
5. 모든 조건을 충족한 파일만 조직의 이미지 보관소 → OS → 버전 → x86_64에 [제작 절차](#build), [배포 절차](#deploy), SHA-256과 함께 보관합니다. 새 다운로드본의 재사용이 확인된 뒤 이전 리비전을 정리합니다.

## 배포 및 최초 접속 { #deploy }

**첫 로그인은 Mold 콘솔에서 VM 전용 로컬 계정을 만들어 진행합니다.** 처음 부팅할 때 이 VM에서만 쓸 암호를 직접 설정합니다. 공통 암호는 없습니다. SSH는 별도 계정 `cloudadmin`과 키 쌍을 사용합니다.

이 이미지는 Microsoft 영문 64비트 평가판입니다. 비공개 시험용으로만 사용하세요. 평가 기간은 90일이며 인터넷 활성화가 필요합니다. 사용 조건은 [Microsoft 평가 센터](https://www.microsoft.com/en-us/evalcenter/evaluate-windows-11-enterprise)에서 확인하세요. 이미 템플릿이 있으면 2단계부터 시작합니다.

### 1. Mold에 등록하기

1. 계정과 프로젝트를 선택하고 **이미지 → 템플릿 → 로컬에서 템플릿 업로드**를 엽니다.
2. 이 폴더의 `ABLESTACK-Windows11-Enterprise-26H2-Eval-x86_64-20261225-r4.qcow2` 파일을 선택합니다. .sha256 파일은 업로드하지 않습니다. 로컬 업로드가 제공되지 않으면 관리자에게 제한된 임시 URL을 요청해 **URL로 템플릿 등록**에 입력합니다.
3. 아래 항목을 설정한 뒤 **확인**을 누릅니다.

| 항목 | 설정 |
|---|---|
| 이름 | Windows 11 Enterprise 26H2 Evaluation (UEFI) |
| 존 | 배포할 존 |
| 하이퍼바이저 / CPU 아키텍처 / 형식 | KVM / x86_64 / QCOW2 |
| 운영체제 유형 | Windows 11 (64-bit) |
| SSH 키 사용 | 활성화 |
| 공개 / 추천 / 추출 가능 / 비밀번호 관리 사용 | 모두 체크 해제 |

**이미지 → 템플릿 → 등록한 이름**에서 해당 존의 상태가 다운로드 완료로 바뀌면 사용할 수 있습니다. 임시 URL은 닫으세요.

### 프로세스 관리 준비

관리자는 VM이 이동할 수 있는 모든 KVM 호스트에 Tools v0.11.1 빌드 314 (2f3ddfb)와 일치하는 기본 RPM 또는 이 빌드의 Windows DLL을 지원하는 패키지를 설치하세요. 버전 번호가 같아도 빌드에 따라 DLL 해시가 다릅니다. VM에서 프로세스 관리 도구가 필요하다는 안내가 계속 나오면 관리자에게 호스트 패키지와 Windows 통합 ISO의 빌드 확인을 요청하세요.

### 2. SSH 키 쌍 준비

**컴퓨트 → SSH 키 쌍 → SSH 키 쌍 생성**에서 이름에 `mold-windows`를 입력합니다. **공개 키** 칸은 비우고 **확인**을 누릅니다. 결과 창에서 **다운로드**로 `mold-windows.key`를 저장한 뒤 닫습니다. 개인 키는 다시 다운로드할 수 없습니다. 기존 공개 키를 등록한다면 해당 칸에 .pub 내용 한 줄을 붙여 넣고 원래 개인 키로 접속합니다.

### 3. VM 만들기

1. **컴퓨트 → 가상머신 → 가상머신 추가**에서 존과 등록한 템플릿을 선택합니다. 4 vCPU, 메모리 8 GiB 이상의 서비스 오퍼링을 권장합니다.
2. ROOT 디스크는 64 GiB 이상으로 두고 기본 SCSI를 유지합니다. vTPM 2.0을 활성화하세요. **확장 모드**에서 **부팅 유형 → UEFI**, **부팅 모드 → Secure**를 선택하세요. BIOS로는 사용할 수 없습니다.
3. 기본 연결은 DHCP와 Mold 메타데이터를 제공하는 네트워크를 선택하세요. 다른 DHCP 서버가 동시에 응답하지 않게 합니다. 격리 L2를 쓰면 ConfigDrive 제공 네트워크를 선택하고 IP 주소를 따로 준비합니다. 외부 시간 서버는 필요하지 않습니다.
4. **SSH 키 쌍**에서 위 키를 고릅니다. VM 이름은 영문자로 시작하고 영문·숫자·하이픈으로 15자 이내에서 지정하세요. 일반 DHCP 네트워크는 사용자 데이터가 필요 없습니다.
5. **가상머신 시작**을 켜고 **VM 시작**을 누릅니다.

**호스트 이동 제한** — Windows 11에서는 vTPM을 유지하세요. 호스트 간 vTPM 상태 전송을 지원하지 않는 Mold에서는 TPM 식별 정보를 보호하기 위해 vTPM이 있는 VM의 라이브 마이그레이션을 차단합니다. 이동을 위해 TPM을 제거하거나 초기화하지 마세요. 호스트 정비 전 관리자가 해당 VM의 배치와 복구 방법을 확인해야 합니다.

#### DHCP가 없는 L2에서 고정 주소 설정하기

가상머신 추가 화면에서 **확장 모드 → 사용자 데이터 → 수동 User Data 입력**을 열고 아래 내용을 그대로 붙여 넣습니다. Base64로 변환하지 마세요. 예시 주소와 접두사 길이는 해당 네트워크에서 할당받은 값으로 바꾸세요. 첫 줄도 함께 입력합니다. NIC가 하나인 VM에서 사용하며, 게이트웨이와 DNS가 필요하면 콘솔 로그인 후 네트워크 설정에 추가합니다.


```powershell
#ps1_sysnative
$nic = (Get-NetAdapter | Where-Object Status -eq Up | Select-Object -First 1).ifIndex
New-NetIPAddress -InterfaceIndex $nic -IPAddress 192.0.2.25 -PrefixLength 24
```


### 4. 콘솔에서 첫 계정 만들기

1. **컴퓨트 → 가상머신 → VM 이름 → 콘솔 보기**를 엽니다. 최초 부팅에는 장치 구성과 자동 재시작이 있습니다. **Just a moment**와 업데이트 확인이 끝날 때까지 기다립니다.
2. 국가와 키보드를 선택해 각각 **Yes**를 누릅니다. 추가 배열이 필요 없으면 **Skip**을 누릅니다.
3. **Who’s going to use this device?**에 새 로컬 관리자 이름을 입력합니다. 예약된 Administrator와 SSH용 cloudadmin은 사용하지 않습니다. **Next**를 눌러 암호를 두 번 입력한 뒤 보안 질문 세 개와 답을 각각 설정합니다. 암호와 답은 VM별로 안전하게 관리하세요.
4. 업데이트 화면이 나오면 설치를 마치거나 **Update later**를 선택합니다. 바탕 화면이 열리면 첫 계정이 준비된 것입니다. VM 이름이 적용되도록 바탕 화면이 열린 후 1분 이상 기다립니다. 작업을 저장하고 **Mold → 컴퓨트 → 가상머신 → VM 이름 → 중지**에서 정상 종료한 뒤 **시작**합니다. 첫 설정 중에 생긴 시각 편차가 보정 한도를 넘으면 Windows 메뉴의 다시 시작만으로는 복구되지 않을 수 있습니다.
5. 잠금 화면에서 Enter를 누르고 직접 만든 계정과 암호로 로그인합니다. 다른 계정이 선택돼 있으면 해당 로컬 계정을 선택하거나 사용자 이름에 .\사용자이름을 입력합니다. SSH 장애 시에도 이 계정으로 콘솔에서 로그인해 PowerShell에서 ipconfig /all과 Get-Service sshd를 확인하세요.
6. 이 템플릿은 장치 자동 암호화를 끈 상태로 배포됩니다. BitLocker가 필요하면 VM별로 활성화하고 복구 키를 별도 보관하세요.

첫 설정 중에는 PowerShell 초기 최적화와 Cloudbase-Init 실행에 시간이 걸립니다. SSH 키와 프로세스 관리가 준비될 때까지 기다리세요. 격리망에서는 별도로 인터넷 활성화 경로를 준비해야 합니다.

### 5. SSH로 접속하기

**컴퓨트 → 가상머신 → VM 이름 → NIC**에서 접속할 IP를 확인합니다. L2에서 주소가 비어 있거나 169.254로 시작하면 콘솔에서 `ipconfig`로 실제 주소를 확인하세요. 일반망에서 올바른 DHCP 임대를 받지 못하면 키와 사용자 데이터가 적용되지 않을 수 있습니다. DHCP 충돌을 해소한 후 새 VM으로 다시 시작하세요. 컴퓨터 이름이 임시 이름이면 첫 설정을 마친 뒤 한 번 재부팅하세요. 기본 SSH 허용 범위는 VM과 같은 서브넷입니다. 다른 서브넷에서 접속하려면 관리자가 콘솔의 **고급 보안이 포함된 Windows Defender 방화벽 → 인바운드 규칙**에서 관리용 원본 주소에만 TCP 22를 추가 허용하고 Mold 네트워크의 접근 정책도 확인하세요. 콘솔 PowerShell에서 `ssh-keygen -lf C:\ProgramData\ssh\ssh_host_ed25519_key.pub`로 호스트 키 지문을 확인하세요. PC의 PowerShell에서 아래 명령을 실행하고, 연결 시 제시된 지문이 일치하는지 확인합니다.


```powershell
$ip = Read-Host 'VM IP 주소'
ssh -o IdentitiesOnly=yes -i "$HOME\Downloads\mold-windows.key" "cloudadmin@$ip"
```


개인 키를 다른 곳에 보관했다면 경로를 바꿉니다. SSH에 콘솔 계정 암호를 사용하지 않습니다. 키가 거부되면 콘솔에서 VM의 주소와 `C:\Program Files\Cloudbase Solutions\Cloudbase-Init\log\cloudbase-init.log`를 확인하세요.

### 격리망에서 평가판 인증하기

인증은 VM마다 따로 진행합니다. 인터넷에 연결할 수 없는 VM은 평가판 만료로 표시되거나 유예 기간만 부여될 수 있습니다.

1. **컴퓨트 → 가상머신 → VM 이름 → NIC → 네트워크 추가**에서 인터넷 연결이 허용된 임시 네트워크를 선택합니다. 격리망 NIC를 기본으로 유지합니다. 망 분리 정책상 두 네트워크를 동시에 쓸 수 없으면 관리자가 허용한 별도 인증 환경을 이용하세요.
2. **콘솔 보기**에서 임시 어댑터의 IP, 게이트웨이, DNS를 확인합니다. 자동 할당되지 않으면 해당 어댑터의 IPv4 속성에서 관리자가 제공한 설정을 입력합니다. 네트워크 공유나 브리지를 켜지 마세요.
3. Windows 설정에서 **Activation**을 검색해 온라인 인증을 마칩니다. 관리자 명령 프롬프트에서는 slmgr /ato로 인증을 요청하고 slmgr /xpr로 만료일을 확인할 수 있습니다. 인증 처리 중이면 완료를 기다립니다.
4. **NIC**에서 임시 네트워크 이름과 MAC 주소를 대조해 추가한 NIC만 제거합니다. 콘솔에서 격리 주소와 인증 상태를 다시 확인합니다.

### 필수 호스트 시간 동기화

자동 동기화가 적용된 Mold에서 **운영체제 유형을 Windows 11 (64-bit)로 지정**해 VM을 생성하면 현재 KVM 호스트가 자동으로 시간을 보정합니다. VM별 등록이나 추가 설정은 필요 없습니다.

1. **컴퓨트 → 가상머신 → 해당 VM → 상세**에서 **호스트 시간 동기화**를 확인합니다. 첫 부팅과 자동 재시작이 끝나면 정상 또는 보정 완료 상태와 최근 측정 시각을 확인합니다.
2. **상태 변경 이력**에서 연결 중단과 재개를 확인합니다. 측정 시각이 갱신되지 않으면 정상으로 판단하지 마세요.
3. **콘솔 보기**에서 관리자 PowerShell을 열어 Get-Service QEMU-GA 로 서비스 상태를 확인합니다. w32tm /query /source 가 Local CMOS Clock이어도 호스트 보정은 동작합니다. 외부 NTP나 AD 시각 정책과 충돌하거나 평상시 오차가 3초를 초과하면 강제 조정을 보류합니다. 일시정지·복원 뒤 시계가 늦어진 경우 마지막 정상 확인 후 5분 이내에 경과 시간과 측정 여유 0.5초 범위에서만 앞으로 보정할 수 있습니다. 보류가 계속되면 관리자에게 알리세요.
4. 메뉴가 보이지 않으면 관리자에게 관리 서버와 KVM 호스트의 자동 동기화 기능 적용 여부를 확인하세요. QCOW2만 다른 환경에 복사하면 호스트 기능은 따라가지 않습니다. 일반 실행 상태에서는 100ms 초과, 3초 이내 오차를 양방향으로 자동 보정합니다. 3초를 초과해 unsafe-step이 표시되면 먼저 관리자에게 호스트 시계와 정책을 확인한 후, 작업을 저장하고 Mold에서 정상 중지와 시작을 진행하세요.

Windows Time 서비스가 자동으로 실행돼야 합니다. 관리자 PowerShell에서 Get-Service W32Time과 w32tm /query /source를 확인합니다. 초기 설정과 재시작이 끝난 뒤에도 서비스가 중지돼 있으면 Start-Service W32Time으로 복구하고 Mold의 최근 측정값을 확인합니다.

### 기본 방화벽과 수신 포트

Windows Defender 방화벽은 도메인·개인·공용 프로필 모두 켜져 있습니다. 기본 정책은 **인바운드 차단, 아웃바운드 허용**입니다. 아래는 기본 허용 규칙입니다. 서비스 실행 상태, 네트워크 프로필과 조직 정책에 따라 실제 연결 가능 여부가 달라집니다.

| 포트 / 프로토콜 | 용도 | 허용 범위 |
|---|---|---|
| TCP 22 | OpenSSH, cloudadmin 키 로그인 | 모든 프로필에서 LocalSubnet만 허용 |
| UDP 137·138·5355·3702, TCP 5357·5358 | 네트워크 검색 | 개인 프로필, LocalSubnet |
| UDP 1900 | 검색 및 원격 지원 | 도메인·개인, LocalSubnet |
| TCP 135, UDP 3540 | 원격 지원 | TCP는 도메인, UDP는 도메인·개인에서 해당 서비스에 한정 |
| UDP 68·546 | DHCPv4·DHCPv6 클라이언트 | 모든 프로필에서 DHCP 서비스 |
| UDP 5353 | mDNS | DNS Client는 공용·개인에서 LocalSubnet, 도메인에서 모든 원본. Edge 전용 규칙은 모든 프로필에서 모든 원본, WebView2는 LocalSubnet |
| TCP·UDP 7680 | 배달 최적화 | 모든 프로필에서 해당 서비스 |
| TCP 554·8554–8558, UDP 5000–5020·7235 | 미디어 및 무선 디스플레이 | LocalSubnet, 해당 서비스만 |
| TCP·UDP 2177, TCP 2869·10246·10247·23554–23556 | 장치 전송·검색 | 프로필과 장치 범위에 따라 제한 |
| TCP·UDP 7000, TCP 7250·9955 | Windows 앱, 무선 디스플레이, AllJoyn | 앱·서비스별 규칙과 해당 프로필에 한정 |

기본 상태에서 **WinRM(TCP 5985·5986), IPv4 ping 응답, RDP(TCP·UDP 3389), SMB(TCP 445)**를 허용하는 규칙은 활성화돼 있지 않습니다. ping이 실패해도 SSH는 연결될 수 있습니다. 로컬 포트가 수신 중이어도 방화벽에서 차단될 수 있습니다. DHCP나 IPv6 이웃 검색 같은 기본 네트워크 통신과 앱별 예외는 별도로 적용됩니다.

**Mold → 네트워크 → 대상 네트워크**에서 연결된 보안 그룹, ACL 또는 공인 IP 방화벽 규칙을 확인합니다. SSH만 사용할 경우 관리용 원본에서 TCP 22만 허용하세요. Mold 콘솔과 QEMU 게스트 에이전트는 VM의 인바운드 포트를 추가로 열 필요가 없습니다.

활성 프로필과 규칙을 직접 확인하려면 콘솔에서 관리자 PowerShell을 엽니다.


```powershell
Get-NetConnectionProfile
Get-NetFirewallProfile -PolicyStore ActiveStore
Get-NetFirewallRule -PolicyStore ActiveStore -Enabled True -Direction Inbound -Action Allow |
    Select-Object DisplayName, Profile, @{Name='Port';Expression={($_ | Get-NetFirewallPortFilter).LocalPort}}, @{Name='Source';Expression={($_ | Get-NetFirewallAddressFilter).RemoteAddress}}
Get-NetTCPConnection -State Listen
Get-NetUDPEndpoint
```


### 6. 나중에 C: 확장하기

업무 데이터를 백업하고 **스토리지 → 볼륨**에서 해당 VM의 ROOT 볼륨을 선택합니다. **볼륨 크기 변경**에서 더 큰 용량을 선택하고 **확인**을 누릅니다. 작업이 끝나면 **컴퓨트 → 가상머신 → VM 이름**에서 재부팅한 뒤 콘솔의 **디스크 관리**에서 C: 크기를 확인합니다. 추가 공간이 남으면 C:를 우클릭해 **볼륨 확장**을 실행합니다. 이 이미지는 C: 뒤에 복구 파티션을 두지 않고 Windows RE를 비활성화했으므로 별도의 복구 매체를 준비하세요.

### 선택 사항 — 사용자 프로세스 프로필 등록

Windows 11 기본 PowerShell 정책에서 로컬 스크립트 실행이 제한될 수 있습니다. 관리자는 Tools의 등록 스크립트와 프로필 정의를 확인하고, 관리자 PowerShell에서 아래와 같이 해당 프로세스에만 실행 정책을 지정하세요. 예시 경로 및 PID는 등록할 프로그램에 맞게 바꿉니다. 조직 정책이 금지하는 경우 관리자에게 서명된 스크립트를 요청하세요.


```powershell
powershell.exe -NoProfile -ExecutionPolicy RemoteSigned -File "C:\Program Files\ABLESTACK Process Tools\Register-ProcessProfile.ps1" -Definition "C:\Admin\profile.json" -BindPid 1234
```


이후 Mold의 해당 VM 프로세스 관리 화면에서 프로필을 등록하고 승인합니다. 일반 로그인이나 시간 동기화에는 이 과정이 필요하지 않습니다.

### Mold에서 프로세스 확인

**컴퓨트 → 가상머신 → 대상 VM → 프로세스**에서 목록을 새로 고칩니다. 목록이 비어 있으면 콘솔에서 ABLESTACK Tools와 게스트 에이전트가 실행 중인지 확인하세요. 조회된 항목 중 관리 대상으로 등록하고 승인한 프로세스만 제어합니다. 재시작이나 종료 전에는 대상과 서비스 영향을 확인하세요.

## 배포 결과 검증 { #verify }

**검증 범위** — vTPM 2.0을 설정한 평가판 VM에서 최초 부팅, 지역 및 키보드 선택, 로컬 계정 생성과 데스크톱 진입을 확인했습니다. SSH와 시스템 드라이브 확장은 별도 시험 대상입니다. Mold에서 프로세스 목록을 확인하지 못했습니다. 게스트 도구와 해당 OS에 대한 호스트 지원 범위를 확인한 후 재검증해야 합니다.

이 문서의 제작 절차는 해당 이미지의 제작 기록을 기준으로 정리했습니다. 위 결과는 보관한 파일의 무결성을 확인하고 Mold에서 재현한 범위입니다. 설치 원본부터의 신규 제작과 모든 인수 시험을 완료했다는 의미는 아닙니다.

### 등록 상태 확인

Mold에서 등록한 템플릿의 OS 유형과 준비 상태를 파일의 제작 기록과 대조합니다.


![Windows 11 26H2 Enterprise 평가판 템플릿의 KVM 매핑과 준비 상태](../../assets/images/practice/golden/t38.png){ .gui-screen loading=lazy }


### 배포 설정과 결과 확인

가상머신 상세 화면에서 템플릿과 OS 유형을 확인합니다. 펌웨어와 게스트 장치가 제작 기준과 다른 경우에는 입력값과 호스트 지원 범위를 먼저 점검합니다.


![Windows 11 26H2 Enterprise 평가판 배포 대상 템플릿과 OS 유형](../../assets/images/practice/golden/vm38.png){ .gui-screen loading=lazy }


![Windows 11 26H2 Enterprise 평가판 가상머신의 CPU 아키텍처와 부팅 옵션](../../assets/images/practice/golden/mode38.png){ .gui-screen loading=lazy }


![Windows 11 26H2 Enterprise 평가판 최초 배포 VM의 Mold 상태](../../assets/images/practice/golden/state38.png){ .gui-screen loading=lazy }


![Windows 11 지역 선택](../../assets/images/practice/golden/w11f.png){ .gui-screen loading=lazy }


![키보드 설정](../../assets/images/practice/golden/w11h.png){ .gui-screen loading=lazy }


![VM 전용 계정 설정](../../assets/images/practice/golden/w11j.png){ .gui-screen loading=lazy }


![로컬 계정의 최초 로그인 후 데스크톱](../../assets/images/practice/golden/desk38.png){ .gui-screen loading=lazy }


### 운영 승인 전 확인

[공통 검증표](../02-4.md#acceptance)에 따라 콘솔 로그인과 네트워크를 나누어 확인합니다. 사용권이 허용하는 별도 VM에서 키와 시스템 식별자의 독립성, 시간 동기화, 게스트 도구, 디스크 확장과 재부팅 후 데이터 보존 여부를 확인합니다. 지원하지 않는 항목은 사유와 함께 기록합니다.

[골든 이미지 관리로 돌아가기](../02-4.md) · [Mold 템플릿 관리](../../admin-guide/mold/mold-admin-guide-image-template.md)
