#!/bin/bash
# One-time hardening + Docker install for a fresh Ubuntu 24.04 VPS.
# Run as root, ONCE, after you can SSH in with your key:
#   scp deploy/server-setup.sh root@<VPS_IP>:/root/
#   ssh -t root@<VPS_IP> 'bash /root/server-setup.sh'   # -t: passwd needs a TTY
#
# What it does:
#   - creates a non-root `deploy` user (sudo + docker), copying root's SSH keys
#   - disables SSH password login and root login
#   - firewall: allow only SSH, HTTP, HTTPS
#   - fail2ban for SSH, automatic security updates
#   - installs Docker Engine + Compose plugin
#
# Before running: confirm `ssh root@<VPS_IP>` works WITH YOUR KEY (no password),
# otherwise disabling password login will lock you out.

set -euo pipefail

DEPLOY_USER="deploy"

if [[ $EUID -ne 0 ]]; then
  echo "ERROR: run as root." >&2
  exit 1
fi
if [[ ! -s /root/.ssh/authorized_keys ]]; then
  echo "ERROR: /root/.ssh/authorized_keys is empty — add your SSH key first or you will be locked out." >&2
  exit 1
fi

echo "==> Updating packages"
apt-get update
DEBIAN_FRONTEND=noninteractive apt-get -y upgrade
DEBIAN_FRONTEND=noninteractive apt-get -y install \
  ca-certificates curl gnupg ufw fail2ban unattended-upgrades git rclone

echo "==> Creating user '$DEPLOY_USER'"
if ! id "$DEPLOY_USER" &>/dev/null; then
  adduser --disabled-password --gecos "" "$DEPLOY_USER"
fi
usermod -aG sudo "$DEPLOY_USER"
install -d -m 700 -o "$DEPLOY_USER" -g "$DEPLOY_USER" "/home/$DEPLOY_USER/.ssh"
install -m 600 -o "$DEPLOY_USER" -g "$DEPLOY_USER" \
  /root/.ssh/authorized_keys "/home/$DEPLOY_USER/.ssh/authorized_keys"
echo "Set a sudo password for '$DEPLOY_USER':"
passwd "$DEPLOY_USER"

echo "==> Hardening SSH"
# sshd keeps the FIRST value it reads and includes sshd_config.d/*.conf in
# lexical order, so this must sort before provider files like 50-cloud-init.conf.
rm -f /etc/ssh/sshd_config.d/99-hardening.conf
cat > /etc/ssh/sshd_config.d/00-hardening.conf <<'EOF'
PasswordAuthentication no
KbdInteractiveAuthentication no
PermitRootLogin no
PubkeyAuthentication yes
X11Forwarding no
MaxAuthTries 3
EOF
sshd -t
EFFECTIVE="$(sshd -T)"
for want in "passwordauthentication no" "kbdinteractiveauthentication no" "permitrootlogin no"; do
  if ! grep -qx "$want" <<<"$EFFECTIVE"; then
    echo "ERROR: effective sshd config is not '$want' — another file overrides it:" >&2
    grep -ril "${want%% *}" /etc/ssh/sshd_config /etc/ssh/sshd_config.d/ >&2 || true
    exit 1
  fi
done
systemctl reload ssh

echo "==> Firewall"
ufw default deny incoming
ufw default allow outgoing
ufw allow OpenSSH
ufw allow 80/tcp
ufw allow 443/tcp
ufw allow 443/udp
ufw --force enable

echo "==> fail2ban + automatic security updates"
systemctl enable --now fail2ban
dpkg-reconfigure -f noninteractive unattended-upgrades

echo "==> Installing Docker"
install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
chmod a+r /etc/apt/keyrings/docker.asc
# shellcheck disable=SC1091
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] \
https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo "$VERSION_CODENAME") stable" \
  > /etc/apt/sources.list.d/docker.list
apt-get update
DEBIAN_FRONTEND=noninteractive apt-get -y install \
  docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
usermod -aG docker "$DEPLOY_USER"
systemctl enable --now docker

echo
echo "Done. From now on log in as: ssh $DEPLOY_USER@<VPS_IP>"
echo "Root SSH login is now disabled. Test the new login in a SECOND terminal before closing this one."
