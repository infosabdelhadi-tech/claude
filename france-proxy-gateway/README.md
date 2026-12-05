# France Proxy Gateway — Android

**Current phase: 0 (feasibility) — complete. Nothing is implemented. Nothing is tested on hardware.**

Key finding: a no-Root app on the Xiaomi **cannot** force other devices' hotspot traffic through
an HTTP CONNECT proxy or make that fail-closed. The selected feasible design is Architecture C:
the Samsung runs a VpnService client (Always-on + Lockdown) and tunnels (TCP only; UDP/QUIC blocked)
through the Xiaomi gateway/French proxy. See `FEASIBILITY_REPORT.md`.

Documents: FEASIBILITY_REPORT · ARCHITECTURE · SECURITY_MODEL · TEST_PLAN · DECISION_REGISTER · CHANGELOG

## Do this next (5 minutes, no code) — EXP-1
1. On the Xiaomi: install any VPN app, connect it, confirm the Xiaomi's own IP changed.
2. Turn on the Xiaomi's normal Wi-Fi hotspot; join it from the Samsung.
3. On the Samsung open an IP-check site. Report which IP it shows (VPN's or the carrier's).
4. Also send: Xiaomi model, Android version, MIUI/HyperOS version.
