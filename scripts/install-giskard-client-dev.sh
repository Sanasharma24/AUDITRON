pip="${1:-pip}"
rm -f /tmp/auditron*whl* || true
wget https://nightly.link/auditron-AI/auditron/workflows/build/main/auditron-dev.whl.zip -P /tmp
unzip -o /tmp/auditron-dev.whl.zip -d /tmp
$pip install --upgrade "$(ls /tmp/auditron*whl)"
rm -f /tmp/auditron*whl*
