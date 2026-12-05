# ARCHITECTURE (provisional — selected: Architecture C; see DECISION_REGISTER D-003/D-004)

```
C2 (preferred if EXP-2/3/4 pass)

 Samsung A04 (Android 14)                       Xiaomi/Redmi (gateway)
 ┌───────────────────────────┐   Wi-Fi AP      ┌─────────────────────────────┐
 │ any app                   │  (LocalOnly     │ Relay service (TLS, pinned) │
 │   │  all IP (v4+v6)       │   Hotspot,      │   auth Samsung (pairing key)│
 │ ┌─▼─────────────────────┐ │   no internet)  │   per-flow HTTP CONNECT     │──mobile data──▶ French
 │ │ VpnService (Lockdown) │─┼──── TLS ───────▶│   health checks, kill state │                 HTTP(S) proxy
 │ │ TUN → userspace TCP   │ │  protect()ed    └─────────────────────────────┘                    │
 │ │ fake-IP DNS, UDP drop │ │  socket                                                           ▼
 │ └───────────────────────┘ │                                                              Internet (FR exit)
 └───────────────────────────┘

C1 (fallback): Xiaomi = normal manual hotspot "FRANCE_PROXY" (internet source only);
               Samsung VpnService dials French proxy directly via protect()ed socket.
```

## Modules (planned, not implemented)
- `:core-net` — HTTP CONNECT client (HTTP/HTTPS proxy), userspace TCP bridge, fake-DNS, UDP drop, IPv6 handling.
- `:killswitch` — state machine, health checks, retry policy.
- `:gateway` (Xiaomi) — LocalOnlyHotspot control, relay server, setup wizard (Xiaomi/HyperOS settings guide), monitor.
- `:client` (Samsung) — VpnService, Lockdown detection, pairing.
- `:ui` — Compose Material 3, Arabic/French/English, dark navy + turquoise.
- `:security` — Keystore-backed secret store, log redaction.

Two build flavors/modes in one APK: Gateway mode and Client mode.

## Status
Design only. No code. Phase 1 prototypes (probe app for EXP-2..6) come next, after EXP-1.
