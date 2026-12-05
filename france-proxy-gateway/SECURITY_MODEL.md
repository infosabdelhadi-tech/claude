# SECURITY MODEL (draft, Phase 0)

## Assets
Proxy credentials; real IP/location of the user; confidentiality of destination hostnames.

## Adversaries
Carrier/ISP and local Wi-Fi observers; other hotspot clients; a malicious/failed proxy; apps on the phones; a lost/stolen phone.

## Trust boundaries & guarantees
1. **Fail-closed enforcement is delegated to Android Lockdown on the Samsung** (OS-level, survives app crash and reboot). The app detects `isAlwaysOn()` and `isLockdownEnabled()`; if not both true, state is never PROTECTED (SECURITY FAILURE).
2. App-level state machine: `OFFLINE → INITIALIZING → CONNECTING → PROXY CONNECTED → PROTECTED`; any health-check failure → `KILL SWITCH ACTIVE` (TUN stays up, all packets dropped) → retry with backoff → re-verify before leaving. Failure of the tunnel app itself relies on Lockdown.
3. PROTECTED requires, simultaneously: proxy TCP reachable; TLS (if HTTPS proxy) valid; CONNECT authenticated (not 407); exit IP obtained *through* tunnel and geolocated FR; DNS test returns no local resolver; no IPv6 path; Lockdown detected ON; no unexpected underlying-network change.
4. All UDP dropped; DNS answered in-tunnel, resolved at proxy; IPv6 routed into TUN and dropped (or proxied by hostname).
5. In C2: gateway relay holds proxy credentials; Samsung holds only a pairing key; relay↔Samsung is TLS with pinned key.

## Credentials
Android Keystore-wrapped AES-GCM key; encrypted blob in DataStore; `allowBackup=false`; never logged; log redaction filter; no credentials in intents/notifications.

## Proxy protocol implications
Plain HTTP proxy: Basic auth and CONNECT hostnames are visible on the path; HTTPS payload stays TLS. HTTPS-proxy preferred. No automatic downgrade; plaintext requires explicit user acknowledgement and persistent banner.

## Known residual risks (cannot be eliminated without Root)
- Devices joining a normal hotspot **without** our client app are not protected (no gateway-side enforcement exists).
- User can disable Lockdown/VPN in Settings; app can only detect and report.
- Proxy operator sees destination hostnames.
- Geolocation is third-party data.
- Android/OEM may kill the Xiaomi relay (C2): result is loss of service, not a leak.
- UDP-only apps (VoIP, games) will not work.
