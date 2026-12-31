#!/usr/bin/env bash
LOG="/tmp/waydroid-autostart.log"
echo "=== Inicio autoarranque $(date) ===" >> "$LOG"

# 1. Esperar socket Wayland de la sesión GNOME
WDISP="${WAYLAND_DISPLAY:-wayland-0}"
WSOCK="/run/user/$(id -u)/$WDISP"
for _ in $(seq 1 30); do
    [ -S "$WSOCK" ] && break
    sleep 1
done

# 2. Esperar que waydroid-container.service esté activo
for _ in $(seq 1 30); do
    systemctl is-active --quiet waydroid-container && break
    sleep 1
done

# 3. Iniciar sesión Waydroid si no está corriendo
if ! waydroid status 2>/dev/null | grep -q "Session:[[:space:]]*RUNNING"; then
    nohup waydroid session start >> "$LOG" 2>&1 &
    for _ in $(seq 1 60); do
        waydroid status 2>/dev/null | grep -q "Session:[[:space:]]*RUNNING" && break
        sleep 1
    done
fi

# 4. Abrir interfaz gráfica de Android
sleep 3
nohup waydroid show-full-ui >> "$LOG" 2>&1 &
