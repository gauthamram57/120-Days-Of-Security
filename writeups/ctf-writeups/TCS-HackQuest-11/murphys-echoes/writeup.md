# Murphy's Echoes — TCS HackQuest 11 (300 pts)

**Category:** Network Forensics  
**Flag:** `HQ11{a1e4d27be42016364ad4b49904591403}`

## Overview

The capture was a small pcap with a DNS flood, an ICMP burst, and two plain-text status reports. The DNS flood was a distraction; the status report said header inspection was off, so the investigation focused on the packet headers.

## Approach

1. **Inspect the capture** — the pcap has 553 packets: 482 DNS packets, 69 ICMP packets, and two UDP/5001 status reports.
2. **Read the status hint** — the report says payload inspection and DNS inspection are ON, header inspection is OFF, and fragmentation is routine.
3. **Rule out DNS** — the DNS TXT answers are random chaff; the secret is not in the payloads.
4. **Decode the ICMP burst** — the burst has 59 echo requests with the MF flag set, random sequence numbers, IP IDs grouped by high byte `0x4c`, `0x4d`, `0x4e`, and fragment offsets in printable ASCII.
5. **Sort and map** — group by IP ID high byte, sort by the low byte, and treat the fragment offset as an ASCII code. Channel `0x4d` gives the flag; the other channels are decoys.

`capinfos` and `tshark` were used to inspect the pcap, and `solve.py` decoded the channels.

## The code that did the work

```python
if ip[9] == 1 and more_frags:       # ICMP, MF set
    chans[ip_id >> 8][ip_id & 0xff] = flags_frag & 0x1fff
for ch in sorted(chans):
    text = "".join(chr(v) for _, v in sorted(chans[ch].items()))
```

The IP-ID high byte selects a channel, the low byte gives the order, and the fragment offset is the ASCII code. Channel `0x4d` is the flag; the others are decoys.

## Evidence

- `solve.py` — decoder for the IP-ID / fragment-offset covert channel
- `artifacts/Murphys_Echoes_d2F784c60B.pcap` — challenge capture
- `screenshots/terminal-murphys-echoes.png` — the three IP-ID channels and the flag
- `screenshots/terminal-murphys-echoes-2.png` — terminal capture
