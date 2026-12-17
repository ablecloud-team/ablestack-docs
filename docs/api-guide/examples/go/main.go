package main

import (
	"fmt"
	"net/url"
	"os"
	"time"

	"github.com/ablecloud-team/ablestack-mold-go/v2/cloudstack"
)

func main() {
	endpoint := os.Getenv("MOLD_ENDPOINT")
	key, secret := os.Getenv("MOLD_KEY"), os.Getenv("MOLD_SECRET")
	id := os.Getenv("MOLD_VM_ID")
	u, err := url.Parse(endpoint)
	if err != nil || u.Scheme != "https" || u.Host == "" || u.User != nil ||
		u.RawQuery != "" || u.Fragment != "" || key == "" || secret == "" || id == "" {
		fmt.Fprintln(os.Stderr, "HTTPS 주소, 인증 변수와 VM ID를 확인하세요.")
		os.Exit(1)
	}
	client := cloudstack.NewClient(endpoint, key, secret, true)
	client.Timeout(30 * time.Second)
	if len(os.Args) == 2 && os.Args[1] == "guest-network" {
		args := &cloudstack.CustomServiceParams{}
		args.SetParam("virtualmachineid", id)
		var state struct {
			GuestNetworkState struct {
				Status string
			}
		}
		custom, ok := client.Custom.(*cloudstack.CustomService)
		if !ok {
			fmt.Fprintln(os.Stderr, "Mold SDK 버전을 확인하세요.")
			os.Exit(1)
		}
		err := custom.CustomRequest("getVirtualMachineGuestNetworkState", args, &state)
		if err != nil || state.GuestNetworkState.Status == "" {
			fmt.Fprintln(os.Stderr, "게스트 네트워크 응답과 권한을 확인하세요.")
			os.Exit(1)
		}
		fmt.Println(id, state.GuestNetworkState.Status)
		return
	}
	params := client.VirtualMachine.NewListVirtualMachinesParams()
	params.SetId(id)
	result, err := client.VirtualMachine.ListVirtualMachines(params)
	if err != nil {
		fmt.Fprintln(os.Stderr, "VM 조회에 실패했습니다. 인증서와 접근 권한을 확인하세요.")
		os.Exit(1)
	}
	if len(result.VirtualMachines) != 1 || result.VirtualMachines[0].Id != id {
		fmt.Fprintln(os.Stderr, "대상 VM과 계정 범위를 확인하세요.")
		os.Exit(1)
	}
	vm := result.VirtualMachines[0]
	fmt.Println(vm.Id, vm.Name, vm.State)
}
