// Routes observed in the lab navigation. Each entry maps the product UI to a Diplo guide.
export const mold = Object.entries({
  dashboard: 'dashboard', 'compute-vm': 'vm', 'compute-vm-snapshots': 'vmsnapshot', 'compute-kubernetes': 'kubernetes',
  'compute-autoscale': 'autoscalevmgroup', 'compute-vm-group': 'vmgroup', 'compute-sshkeypairs': 'ssh',
  'compute-userdata': 'userdata', 'compute-affinity-group': 'affinitygroup', 'storage-volume': 'volume',
  'storage-snapshot': 'snapshot', 'storage-backup': 'backup', 'storage-bucket': 'buckets',
  'storage-shared-file-system': 'sharedfs', 'network-guest-networks': 'guestnetwork', 'network-vpc': 'vpc',
  'network-security-group': 'securitygroups', 'network-vnf': 'vnfapp', 'network-public-ip': 'publicip',
  'network-as-numbers': 'asnumbers', 'network-sitetosite-vpn': 's2svpn', 'network-vpn-users': 'vpnuser',
  'network-vpn-customer-gateway': 'vpncustomergateway', 'network-guest-vlan': 'guestvlans',
  'network-ipv4-subnets': 'ipv4subnets', 'image-template': 'template', 'image-iso': 'iso',
  'image-kubernetes-iso': 'kubernetesiso', 'automation-controller-templates': 'automationtemplate',
  'automation-controller': 'automationcontroller', 'automation-deployed-packages': 'deployedresource',
  events: 'event', projects: 'project', roles: 'role', accounts: 'account', domains: 'domain',
  'infrastructure-summary': 'infrasummary', 'infrastructure-zones': 'zone', 'infrastructure-pods': 'pod',
  'infrastructure-clusters': 'cluster', 'infrastructure-hosts': 'host', 'infrastructure-primary-storage': 'storagepool',
  'infrastructure-secondary-storage': 'imagestore', 'infrastructure-object-storage': 'objectstore',
  'infrastructure-system-vms': 'systemvm', 'infrastructure-virtual-routers': 'router',
  'infrastructure-internal-lb': 'ilbvm', 'infrastructure-management-server': 'managementserver',
  'infrastructure-cpu-sockets': 'cpusocket', 'infrastructure-db-usage-server': 'metric', 'infrastructure-alerts': 'alert',
  'offerings-compute-offerings': 'computeoffering', 'offerings-disk-offerings': 'diskoffering',
  'offerings-backup-offerings': 'backupoffering', 'offerings-system-offerings': 'systemoffering',
  'offerings-network-offerings': 'networkoffering', 'offerings-vpc-offerings': 'vpcoffering',
  'configration-global-settings': 'globalsetting', 'configration-ldap': 'ldapsetting', 'configration-oauth': 'oauthsetting',
  'configration-backup-repository': 'backuprepository', 'configration-hypervisor-capability': 'hypervisorcapability',
  'configration-guest-os': 'guestos', 'configration-guest-os-hypervisor-mapping': 'guestoshypervisormapping',
  'tools-comments': 'comment', 'tools-usage': 'usage', 'tools-import-export-instances': 'manageinstances',
  'tools-import-data-volumes': 'manageinstances', 'tools-webhooks': 'webhook',
}).map(([id, screen]) => ({route: `/admin-guide/mold/mold-admin-guide-${id}/`, screen: `#/${screen}`}));

export const cube = Object.entries({
  outline: '/system', record: '/system/logs', repository: '/storage', networking: '/network', account: '/users',
  service: '/system/services', 'ablestack-hci': '/ablestack', 'ablestack-vm': '/ablestack',
  'software-updates': '/updates', application: '/apps', 'diagnostic-report': '/sosreport', 'kernel-dump': '/kdump',
  terminal: '/system/terminal', selinux: '/selinux',
}).map(([id, screen]) => ({route: `/admin-guide/cube/cube-admin-guide-${id}/`, screen}));

export const wall = Object.entries({
  'userinterface-guide': '/dashboards', 'dashboard-search': '/dashboards', create: '/dashboards', dashboard: '/dashboards',
  explore: '/explore', alerting: '/alerting/list', preferences: '/profile',
}).map(([id, screen]) => ({route: `/administration/wall/${id}/`, screen}));
