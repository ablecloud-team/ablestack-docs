#!/usr/bin/env bash
# Start in terminal A. In terminal B, stop the same run with "bash service-check.sh stop".
set -euo pipefail
: "${NS:?Set NS}" "${CLIENT:?Set CLIENT}"
for value in "$NS" "$CLIENT"; do
  [[ $value =~ ^[a-z0-9][a-z0-9.-]*$ ]] || exit 2
done
case "${1:-}" in
  start)
    kubectl -n "$NS" exec "$CLIENT" -- sh -ec '
      mkdir /tmp/avail-probe
      trap "rm -f /tmp/avail-probe/stop; rmdir /tmp/avail-probe" EXIT
      i=0
      until test -f /tmp/avail-probe/stop; do
        i=$((i+1))
        ts=$(date -u +%FT%TZ)
        if response=$(wget -q -T 2 -O- http://avail/) &&
           echo "$response" | grep -Eq "^avail-[a-z0-9-]+$"; then
          echo "$ts $i pass $response"
        else
          echo "$ts $i failed -"
        fi
        sleep 1
      done
      echo "END $i"
    '
    ;;
  stop)
    kubectl -n "$NS" exec "$CLIENT" -- touch /tmp/avail-probe/stop
    ;;
  report)
    awk '
      $1=="END" {end=$2; next}
      $3=="pass" || $3=="failed" {
        if ($2 != ++n) bad=1
        if (n==1) first=$1
        last=$1
        if ($3=="pass") {ok++; host[$4]++} else fail++
      }
      END {
        print "UTC",first,last
        printf "total=%d pass=%d failed=%d\n",n,ok,fail
        for (h in host) print h,host[h]
        if (!n || !end || n!=end || bad) {print "incomplete log"; exit 2}
        if (fail) exit 1
      }' "${2:-availability.log}"
    ;;
  *) echo "Usage: bash service-check.sh start|stop|report [log]" >&2; exit 2 ;;
esac
