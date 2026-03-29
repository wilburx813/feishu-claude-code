#!/usr/bin/env bash

set -euo pipefail

SERVICES=(
  "feishu-claude@bot1.service"
  "feishu-claude@bot2.service"
  "feishu-claude@bot3.service"
)

usage() {
  cat <<'EOF'
Usage:
  ./restart-bots.sh           Restart bot1-bot3 services
  ./restart-bots.sh status    Show status for bot1-bot3 services
EOF
}

show_status() {
  systemctl --user status "${SERVICES[@]}" --no-pager
}

restart_services() {
  systemctl --user restart "${SERVICES[@]}"
  show_status
}

case "${1:-restart}" in
  restart)
    restart_services
    ;;
  status)
    show_status
    ;;
  -h|--help|help)
    usage
    ;;
  *)
    echo "Unknown command: $1" >&2
    usage >&2
    exit 1
    ;;
esac
