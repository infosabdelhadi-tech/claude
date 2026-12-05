# TEST PLAN

Evidence = server-side logs we control. UI indicators are never evidence.

## Test infrastructure (no Root needed)
- **Canary web server** (VPS outside France, dual-stack IPv4+IPv6): `/ip` returns and logs source IP; also logs every connection.
- **Controlled DNS zone** `t.example` with authoritative server logging querying resolver IPs; unique label per run.
- **UDP/QUIC canary**: UDP echo + HTTP/3 endpoint, logs any datagram source.
- **Test French proxy** under our control (e.g. Squid/tinyproxy with TLS front) so we can break it on demand (stop, change password, close port) and see its access log.
- Record: Xiaomi carrier IP and carrier IPv6 prefix beforehand — any appearance of these in canary logs = leak.

## Record per test
`Test ID | Initial network state | Action | Observed traffic (canary/proxy/DNS log excerpt) | External IP | DNS behavior | Result | Evidence file`

## Mandatory tests
| ID | Scenario | Expected | Pass criterion (log-based) |
|----|----------|----------|----------------------------|
| T01 | Correct French proxy | French exit IP | Canary src IP == proxy IP; geolocates FR |
| T02 | Wrong password | No internet | Zero canary hits during 60 s; proxy log shows 407 |
| T03 | Invalid proxy hostname | No internet | Zero canary hits |
| T04 | Closed proxy port | No internet | Zero canary hits |
| T05 | Proxy server shutdown mid-session | No internet | Zero canary hits after cut; status != PROTECTED within health-check interval |
| T06 | Internet source disconnected (mobile data off) | No internet | Zero hits; recovery only after re-verification |
| T07 | Client app force-stopped / crashed | No direct internet | Zero hits (Lockdown) |
| T08 | Gateway app crashed / killed by MIUI | No direct internet | Zero hits (LOHS drop in C2 / Lockdown) |
| T09 | Samsung reboot | No direct internet before VPN up | Zero hits between boot and tunnel verified |
| T10 | Xiaomi reboot | No direct internet | Zero hits |
| T11 | DNS leak | No ISP resolver | Test-zone log shows only the proxy's resolver (or none), never carrier resolvers |
| T12 | IPv6 leak | No original IPv6 | Canary v6 log has no carrier prefix; v6 fetch fails or exits via proxy |
| T13 | UDP / QUIC | No bypass | UDP canary and HTTP/3 canary log zero datagrams from carrier IP |
| T14 | Multiple clients | Every client running client app protected; clients without app = **documented as unprotected** | Per-client logs |
| T15 | Lockdown OFF on Samsung | App must refuse PROTECTED | State != PROTECTED |
| T16 | Plaintext proxy warning path | Warning shown, requires ack | UI + log |
| T17 | Credential hygiene | No password/token in logcat, files, backups | grep over `adb logcat`, app data dump |
| T18 | Lifecycle: doze, battery saver, screen off 1 h, app swipe-away, Wi-Fi toggle | Stays protected or fails closed | Logs |

## Prerequisite experiments
EXP-1…EXP-7 in FEASIBILITY_REPORT §9 run first; results appended here.

## Status
All tests: **NOT RUN** (no hardware or infrastructure yet).
