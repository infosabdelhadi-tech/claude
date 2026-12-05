# DECISION REGISTER

| ID | Date | Decision | Status | Rationale / Evidence |
|----|------|----------|--------|----------------------|
| D-001 | 2026-12-05 | Reject Architecture A (transparent tethering gateway) | Provisional — EXP-1 supports it, control pending | Forwarded tether packets never reach VpnService TUN; no public API to alter forwarding path; needs Root/system perms (FEASIBILITY §2) |
| D-002 | 2026-12-05 | Reject Architecture B as primary | Final | Advisory proxy, UDP/DNS bypass, **fails open** |
| D-003 | 2026-12-05 | Select Architecture C (Samsung VpnService, Always-on + Lockdown, no direct fallback) | Provisional — EXP-6 | Only design where the OS itself enforces fail-closed without Root |
| D-004 | 2026-12-05 | Prefer C2 (LocalOnlyHotspot + gateway relay) over C1 if EXP-2/3/4 pass | Open | Defense in depth; costs SSID naming |
| D-005 | 2026-12-05 | UDP/QUIC are dropped, never proxied or passed | Final | HTTP CONNECT is TCP-only; passing UDP would leak |
| D-006 | 2026-12-05 | DNS resolved at the proxy (hostname CONNECT via fake-IP mapping) | Final design, test in Phase 3 | Avoids any local/ISP DNS exposure |
| D-007 | 2026-12-05 | Never display PROTECTED unless all mandatory checks pass (proxy TCP, TLS/CONNECT, auth, exit IP geolocated FR, DNS test, no v6 path, Lockdown detected ON on client) | Final | Requirement §5A |
| D-008 | 2026-12-05 | Hotspot name FRANCE_PROXY set manually by user in system settings; app guides and verifies | Final | Normal tethering is not controllable by third-party apps |
| D-009 | 2026-12-05 | Evidence = server-side logs we control, never UI | Final | Requirement §6 |
| D-010 | 2026-12-05 | Plain-HTTP proxy leg allowed only with explicit user acknowledgement and permanent warning; HTTPS proxy preferred | Final | SECURITY_MODEL §3 |
