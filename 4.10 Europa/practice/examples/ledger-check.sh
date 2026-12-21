#!/bin/bash
set -eu
cd /var/lib/dr-ledger
{
  echo "DR exercise - synthetic data only"
  sqlite3 -readonly -header -column ledger.db 'PRAGMA integrity_check;SELECT * FROM ledger ORDER BY id;'
  sha256sum ledger.db
} >/etc/issue.d/ledger.issue
