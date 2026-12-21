#!/usr/bin/env bash
# 10.2 전용 클러스터에서 새 자원만 만듭니다.
set -euo pipefail
: "${NS:?Set NS}" "${SC:?Set SC}" "${OFFERING:?Set OFFERING}"
: "${W1:?Set W1}" "${W2:?Set W2}"
[[ $W1 != "$W2" ]]
for name in "$NS" "$SC" "$W1" "$W2" "$OFFERING"; do
  [[ $name =~ ^[a-z0-9][a-z0-9.-]*$ ]] || exit 2
done
case "${1:-}" in
  init)
    kubectl create namespace "$NS"
    kubectl create -f - <<EOF
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: $SC
provisioner: csi.cloudstack.apache.org
parameters:
  csi.cloudstack.apache.org/disk-offering-id: "$OFFERING"
volumeBindingMode: WaitForFirstConsumer
reclaimPolicy: Delete
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: receipts
  namespace: $NS
spec:
  accessModes: [ReadWriteOnce]
  storageClassName: $SC
  resources:
    requests:
      storage: 2Gi
---
apiVersion: v1
kind: Service
metadata:
  name: receipts
  namespace: $NS
spec:
  selector:
    app: receipts
  ports:
    - port: 80
      targetPort: 8080
EOF
    ;;
  a|b)
    web=$W1
    client=$W2
    if [[ $1 == b ]]; then web=$W2; client=$W1; fi
    kubectl -n "$NS" create -f - <<EOF
apiVersion: v1
kind: Pod
metadata:
  name: portal-$1
  labels:
    app: receipts
spec:
  nodeSelector:
    kubernetes.io/hostname: $web
  containers:
    - name: web
      image: busybox:1.36.1
      command: ["httpd", "-f", "-p", "8080", "-h", "/www"]
      volumeMounts:
        - name: data
          mountPath: /www
  volumes:
    - name: data
      persistentVolumeClaim:
        claimName: receipts
---
apiVersion: v1
kind: Pod
metadata:
  name: diag-$1
  labels:
    role: reader
spec:
  nodeSelector:
    kubernetes.io/hostname: $client
  containers:
    - name: client
      image: busybox:1.36.1
      command: ["sleep", "14400"]
EOF
    ;;
  restrict)
    kubectl -n "$NS" create -f - <<EOF
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: only-readers
spec:
  podSelector:
    matchLabels:
      app: receipts
  policyTypes: [Ingress]
  ingress:
    - from:
        - podSelector:
            matchLabels:
              role: reader
      ports:
        - protocol: TCP
          port: 8080
EOF
    ;;
  *) echo "Usage: bash koral-lab.sh init|a|restrict|b" >&2; exit 2 ;;
esac
