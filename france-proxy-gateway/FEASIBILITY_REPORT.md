# FEASIBILITY REPORT — France Proxy Gateway (Phase 0)

Status: **Phase 0 complete (desk research). No hardware experiments run yet.**
Date: 2026-12-05

## 0. Evidence rules (read first)

This report was written in a cloud container with **no Android SDK, no adb and no phone**.
The AOSP source site (android.googlesource.com) was blocked from this container, so I could not
re-read the Tethering/Connectivity source in this session. Every claim below is tagged:

| Tag | Meaning |
|-----|---------|
| **[DOC]** | Stated in public Android developer documentation / API reference (from prior knowledge, API-level facts that are stable) |
| **[ARCH]** | Follows from Android's documented architecture (netd / kernel forwarding / UID rules); high confidence, but not re-read in this session |
| **[EXP-n]** | Not yet verified. Must be settled by experiment n in section 9 on the real devices before anything depends on it |
| **[XIAOMI]** | Vendor/firmware dependent; community-reported, must be tested on the actual Xiaomi/Redmi model |

Nothing in this report is a demonstrated packet-level result. Nothing may be called "protected" yet.

## 1. Executive verdict

| Requirement | Verdict |
|---|---|
| A. Gateway phone's *own* traffic through a VPN | **Possible** (VpnService) — but irrelevant to the goal |
| B. Transparent routing of *tethered Wi-Fi clients* through VpnService / HTTP CONNECT proxy, no Root | **Not possible by any public API** [ARCH] (final confirmation: EXP-1) |
| Android Lockdown protecting tethered clients | **No** — it applies to apps (UIDs) on the device itself [ARCH] (EXP-1) |
| App creates a normal internet-sharing hotspot named `FRANCE_PROXY` | **Not possible for a third-party app** [DOC]; user must create it in Settings (one-time) |
| App creates `LocalOnlyHotspot` | Possible, but **no internet sharing**, SSID/password system-chosen on most API levels [DOC] |
| Architecture A (transparent gateway) | **Rejected** — requires Root / system privileges |
| Architecture B (local proxy server on hotspot) | Feasible but **cannot meet fail-closed or "all traffic"**; rejected as the primary design |
| Architecture C (client-side VpnService on Samsung, always-on + Lockdown) | **Feasible; the only design that can meet acceptance criteria 3 and 4 without Root**, with documented limits (TCP only, UDP/QUIC blocked) |

**Recommendation: Architecture C**, in the variant "C2" (gateway relay on a LocalOnlyHotspot) if
experiments EXP-3/EXP-4 pass on the Xiaomi, otherwise "C1" (Samsung connects to the French proxy
through a normal manually-configured `FRANCE_PROXY` hotspot, fail-closed enforced solely by the
Samsung's Lockdown). Details in section 6 and DECISION_REGISTER.md.

The requirement as literally written — *"any device that joins the Xiaomi hotspot is forced through
the proxy, fail-closed, on the gateway side"* — **cannot be delivered without Root.** The
requirement as restricted to *"the Samsung A04, which runs our client app"* **can**.

## 2. Two different capabilities (A vs B)

**A. Gateway phone's own traffic through a VPN.** `VpnService` creates a TUN interface; Android
installs routing rules so that *sockets created by apps on this device* are sent into it [DOC].

**B. Hotspot clients' traffic through that VPN.** Tethered packets are not created by any app on the
gateway. They arrive on the AP interface (e.g. `wlan1`/`ap0`/`swlan0`) and are **forwarded in the
kernel/netd (IP forwarding + NAT + tether offload/BPF)** to the *upstream network* chosen by
Android's Tethering module [ARCH]. They never traverse a socket owned by an app, so they never reach
the TUN fd that `VpnService` hands to the app [ARCH]. In addition, the tethering module selects a
physical upstream (cellular/Wi-Fi/Ethernet); I recall VPN networks being excluded as tether upstream
[ARCH, EXP-1]. Whatever the exact selection logic, there is **no public API** to (a) choose the
upstream, (b) insert a packet filter in the forwarding path, or (c) receive forwarded packets in
userspace. Doing so needs `iptables`/`ip rule`/`tc` (Root) or system-signature permissions such as
`TETHER_PRIVILEGED`, `NETWORK_STACK`, `MANAGE_NETWORK_POLICY`.

Therefore A ≠ B, and B is not achievable. This is the pivotal finding.

## 3. Question-by-question findings

### 3.1 VpnService capabilities and limits
- Provides a TUN fd; app reads/writes raw IP packets, so it must implement its own userspace TCP/IP
  handling (or embed one, e.g. a tun2socks-style stack) to turn flows into HTTP CONNECT [DOC].
- Needs one-time user consent (`VpnService.prepare()`), shows a persistent key icon [DOC].
- Only **one** VPN app active at a time per user [DOC] → the Xiaomi cannot also run a different VPN.
- Per-app include/exclude (`addAllowedApplication` / `addDisallowedApplication`), `addRoute`,
  `addDnsServer`, IPv6 routes, `setBlocking`, `setUnderlyingNetworks`, `protect(Socket)` [DOC].
- `protect()`ed sockets bypass the VPN. Under Lockdown they are still allowed — this is how the VPN
  app's own transport socket reaches the network [DOC/ARCH, EXP-6].
- `VpnService.isAlwaysOn()` and `isLockdownEnabled()` (API 29+) let the app *detect* the user's
  settings; the app **cannot enable** them [DOC]. So "Always-on + Lockdown" is a manual step.
- Carries IP only. HTTP CONNECT proxies tunnel **TCP only**; UDP/QUIC cannot be proxied through them.

### 3.2 Hotspot / tethering APIs (third-party app, no Root)
- `WifiManager.startLocalOnlyHotspot()` (API 26+): public, but gives a hotspot **without internet
  sharing**, requires location/nearby-devices permission and Location services on, and SSID/password
  are generated by the system [DOC]. Newer API levels add a variant that accepts a configuration
  [EXP-2: check on the Xiaomi's actual API level; do not assume].
- Starting/configuring a *normal* tethering hotspot (`TetheringManager.startTethering`,
  `WifiManager.setSoftApConfiguration`, legacy `setWifiApConfiguration`) is `@SystemApi`/hidden or
  a no-op for third-party apps; needs `TETHER_PRIVILEGED`/`NETWORK_SETTINGS`-class permissions
  [DOC]. → **The app cannot name the hotspot `FRANCE_PROXY` nor turn it on.** Guided manual workflow
  only (deep-link to Settings; MIUI/HyperOS screen varies) [XIAOMI].
- Connected-client count: the public API surface for this is limited; reading `/proc/net/arp` and
  `ip neigh` is blocked for normal apps since Android 10 [DOC]. Dashboard must show
  "unavailable" unless an experiment (EXP-5) finds a legitimate source (e.g. gateway-side count of
  authenticated Samsung sessions, which we control — that is reliable).
- Simultaneous Wi-Fi-client + hotspot (internet from Wi-Fi, share via Wi-Fi) depends on the chip,
  vendor HAL and firmware [XIAOMI, EXP-3]. Mobile data → hotspot is the baseline.

### 3.3 Xiaomi / Redmi (MIUI / HyperOS) [XIAOMI]
Android version and model are "to be detected". Known classes of problem to test, not assume:
aggressive background killing of foreground services; Autostart permission; battery saver
"No restrictions" per-app; "Display pop-ups while running in background"; lock-in-recents;
vendor Wi-Fi sharing/repeater features that differ from AOSP tethering; hotspot auto-off timers;
Data-saver interactions. All must be listed in the in-app setup wizard and tested for lifecycle
survival (acceptance criterion 6).

### 3.4 Does Lockdown protect tethered clients?
No [ARCH]. "Block connections without VPN" is enforced per-UID in netd/firewall rules for apps on that
phone. Forwarded tethered packets carry no local UID. It protects only the phone it is enabled on.
→ It **is** useful on the Samsung (Architecture C). EXP-1 confirms on hardware.

### 3.5 Local HTTP proxy server (Architecture B) limits
- Binding a listening socket on a non-privileged port on the hotspot interface works without Root [DOC].
- Client must set a manual Wi-Fi proxy (host:port, per-SSID). Android's system proxy is *advisory*:
  honored by Chrome and apps using the platform/OkHttp default `ProxySelector`; ignored by apps with
  their own network stack, raw sockets, QUIC/UDP, many games, and VoIP [DOC/ARCH].
- **TikTok:** it uses a custom networking stack; I expect it **not** to reliably honor the Wi-Fi proxy
  [EXP-7]. **Samsung system apps/services** (Play Services, Samsung cloud, updaters) are likewise
  not guaranteed to honor it [EXP-7].
- DNS and UDP bypass the proxy; with a normal hotspot the client simply has direct internet
  *around* the proxy. Stopping the proxy does not cut the client — **it fails open**. Unacceptable.

### 3.6 IPv4 / IPv6 / DNS / UDP / QUIC / TCP controllability
| Item | Gateway-side (hotspot forwarding) | Client-side VpnService (Arch. C) |
|---|---|---|
| TCP | not controllable | controllable → HTTP CONNECT |
| UDP / QUIC | not controllable | **cannot be proxied** via HTTP CONNECT; **drop** (apps fall back to TCP; Chrome does) |
| DNS | not controllable | controllable: answer in-tunnel, resolve **at the proxy** by sending hostnames in CONNECT (fake-IP mapping); block port 53/853 to anywhere else |
| IPv6 | not controllable | route `::/0` into TUN and drop/handle in tunnel; no v6 on underlying path used by our code |
| Encrypted DNS (DoH in app) | n/a | is just TCP/443 → goes via CONNECT like any HTTPS; OK |

Known limits even in C: VoIP/gaming/UDP-only apps will not work; Android "Private DNS" and
captive-portal probes need explicit handling; apps that pin to IP literals work via CONNECT to the IP.

## 4. Architecture comparison

| | A Transparent gateway | B Local proxy on hotspot | C Client VPN (Samsung) |
|---|---|---|---|
| Needs Root/system perms | **Yes** | No | No |
| All client TCP via proxy | n/a | No (advisory) | **Yes** (full-tunnel, if Lockdown on) |
| UDP/QUIC | n/a | leaks | **Blocked** (no leak, no function) |
| DNS leak-proof | n/a | No | **Yes** (by design; test) |
| IPv6 leak-proof | n/a | No | **Yes** (by design; test) |
| Fail-closed on proxy failure | n/a | **No** | **Yes** (tunnel drops; Lockdown blocks everything else) |
| Fail-closed on app crash / reboot | n/a | **No** | **Yes** (OS-enforced Lockdown) — [EXP-6] |
| Protects arbitrary other clients | n/a | No | **No** — only devices running the client app |
| Name `FRANCE_PROXY` set by app | n/a | No (manual) | No (manual, or random in C2) |
| Verdict | Rejected | Rejected | **Selected** |

## 5. Variants of Architecture C

- **C1 — Direct-to-proxy.** Xiaomi = ordinary internet-sharing hotspot (user names it `FRANCE_PROXY`
  in Settings). Samsung VPN app dials the French HTTP(S) proxy itself, through `protect()`ed sockets.
  Xiaomi runs no app logic. Fail-closed is *entirely* the Samsung's Lockdown. Xiaomi app reduces to
  a setup wizard + monitor. Simple, but the Xiaomi's role is then only "internet source".
- **C2 — Gateway relay on LocalOnlyHotspot (defense in depth).** Xiaomi app opens a
  LocalOnlyHotspot (no internet for clients, by construction), runs a TLS relay on the gateway IP.
  Samsung's VPN app tunnels only to that relay; the relay holds the proxy credentials, authenticates,
  and talks to the French proxy over mobile data. Anything not going through the relay has **no
  route to the internet at the access point**, in addition to Lockdown on the Samsung. Costs:
  SSID/password system-chosen (so not literally `FRANCE_PROXY` unless the OS version allows,
  EXP-2), possible Xiaomi restrictions on LOHS (EXP-3), Samsung "no internet" Wi-Fi handling (EXP-4).
- **Selection rule:** use C2 if EXP-2/3/4 pass on the real devices; else C1. Both satisfy criterion 3/4
  only with Lockdown ON at the Samsung.

## 6. Honest mapping to acceptance criteria

| # | Criterion | Status under C |
|---|---|---|
| 1 | Xiaomi provides the Wi-Fi network | Yes, but SSID set manually (C1) or system-assigned (C2) |
| 2 | Samsung connects | Expected; EXP-4 |
| 3 | Samsung traffic uses authenticated French proxy | **TCP: yes by design. UDP/QUIC: blocked, not proxied.** Unproven until packet tests |
| 4 | No direct fallback under tested failures | By design via Lockdown (+LOHS in C2). Unproven until Phase 3/5 tests |
| 5 | DNS / IPv6 do not expose origin | By design; unproven |
| 6 | Survives lifecycle events | Xiaomi/HyperOS dependent [XIAOMI] |
| 7 | No Root | Yes |
| 8 | Works on real devices | **Not yet tested** |

Not achievable under any architecture: protecting *arbitrary third-party devices* that join the
hotspot without our client app; gateway-enforced kill switch on a normal hotspot.

## 7. Security consequences of HTTP proxy / CONNECT
- A plain `http://` proxy leg is **not encrypted**: Basic credentials are sent in clear, and the
  CONNECT target hostname is visible to the Wi-Fi/ISP path. HTTPS payload stays end-to-end TLS, but
  metadata (hostnames, timing, volume) leaks to anyone on the path between us and the proxy.
- Rule: prefer **HTTPS proxy** (TLS to the proxy, CONNECT inside). If the provider offers only
  plaintext HTTP, the app must show a persistent warning and refuse the "PROTECTED" state unless the
  user explicitly acknowledges (see SECURITY_MODEL.md). No silent HTTP fallback when TLS fails.
- In C2 the Samsung↔relay leg uses TLS with a pinned key (pairing via QR), independent of WPA.
- The French proxy operator sees all destination hostnames and, for non-TLS traffic, content.
- "Country = France" is derived from an external IP geolocation lookup made *through* the tunnel; geo
  databases can be wrong. It is reported as "geolocated as FR by <source>", not as a guarantee.

## 8. Proof requirements (no UI-only evidence)
Server-side ground truth under our control is the evidence source (no Root needed): a canary web
server (dual-stack) that logs source IP; a controlled authoritative DNS server for a test zone
that logs the recursive resolver IPs; a proxy we operate that logs its clients; an UDP echo/QUIC
canary. A test passes only if these logs show the expected sources and **no** unexpected hits.
See TEST_PLAN.md.

## 9. Experiments required before Phase 2 (all on real hardware, ≤ 1 hour total, no custom code needed for 1)

| ID | Question | How | Pass/Decision |
|----|----------|-----|---------------|
| **EXP-1** | Does tethered traffic enter the Xiaomi's VPN? Does Lockdown affect clients? | Install any existing VPN app on Xiaomi, connect it, enable hotspot (manual), join Samsung, browse an IP-check page on Samsung | Samsung shows carrier IP, not VPN IP ⇒ architecture A/B-VPN dead (expected). Repeat with Xiaomi Lockdown on |
| EXP-2 | Xiaomi Android/API level, LOHS config options, can SSID be set? | Probe app / `adb shell getprop`, `dumpsys wifi` | Decides FRANCE_PROXY naming in C2 |
| EXP-3 | LOHS works on Xiaomi (mobile data upstream, background survival, Wi-Fi-client concurrency)? | Probe app | Decides C2 vs C1 |
| EXP-4 | Samsung A04 stays connected to a no-internet AP under Lockdown + our VPN? Samsung "switch to mobile data"/auto-switch behaviour? | Probe VPN on Samsung | Decides C2 |
| EXP-5 | Any legitimate client-count source on Xiaomi | Probe app | Else show gateway-side session count only |
| EXP-6 | Under Always-on+Lockdown: are `protect()`ed transport sockets allowed; is everything else blocked after app kill / reboot? | Probe VPN + canary server | Core kill-switch proof |
| EXP-7 | TikTok / Samsung system apps vs Wi-Fi proxy | Manual proxy on Samsung | Documents why B is rejected |

## 10. Next step
Phase 1 starts after the owner runs EXP-1 (no code) and shares the result, plus Xiaomi model,
Android/HyperOS version. If EXP-1 unexpectedly shows tethered traffic *is* tunneled by the Xiaomi's
VpnService on that firmware, Architecture A would be re-opened and this report revised.

## 11. Target device facts (owner-supplied screenshots, 2026-12-05)
- Client: Samsung Galaxy A04 SM-A045F/DS, Android 14 (API 34), One UI 6.1, kernel 4.19.191, security patch 2026-08-05.
- Consequences: `isAlwaysOn()`/`isLockdownEnabled()` available (API 29+); Android 14 foreground-service-type rules apply to the client app; Samsung "switch to mobile data" behaviour to be tested in EXP-4.
- Gateway: Redmi 12, Xiaomi HyperOS 2.0.210.0, Android 15 (API 35, build AP3A.240905.015.A2), security patch 2026-09-01.
- Consequences: on API 35 I expect LocalOnlyHotspot to give system-chosen SSID/password (config variant believed to be a later API level; verify in EXP-2) -> C2 cannot be named FRANCE_PROXY, C1 can (manual). HyperOS background-kill/autostart/battery rules must be in the setup wizard. STA+AP concurrency on this model unknown (EXP-3).
- Still missing: EXP-1 result (does a Xiaomi-side VPN carry tethered traffic).

## 12. EXP-1 result (owner, 2026-12-05) — PROVISIONAL
- Redmi 12 with Super Proxy (VPN-based) active: ifconfig.me = 31.169.69.76 (Turkey), VPN icon shown.
- Samsung A04 joined the Redmi's hotspot at the same time: ifconfig.me = 105.66.132.133 (not the proxy IP).
- Reading: tethered client traffic did NOT enter the gateway's VPN. Consistent with section 2; Architecture A stays rejected.
- Caveat: control still pending — Samsung may have used its own mobile data. Control: stop VPN on Redmi, confirm Redmi shows 105.66.132.133; if not, repeat with Samsung mobile data off.
