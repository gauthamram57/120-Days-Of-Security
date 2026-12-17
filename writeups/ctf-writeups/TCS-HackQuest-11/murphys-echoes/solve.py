#!/usr/bin/env python3
"""Murphy's Echoes: decode the ICMP fragment-offset covert channel."""
import collections
import pathlib
import struct

pcap = pathlib.Path("artifacts/Murphys_Echoes_d2F784c60B.pcap")
data = pcap.read_bytes()
off = 24
chans = collections.defaultdict(dict)
while off < len(data):
    _, _, caplen, _ = struct.unpack("<IIII", data[off:off + 16])
    off += 16
    ip = data[off + 14:off + caplen]          # skip Ethernet header
    off += caplen
    ip_id = struct.unpack("!H", ip[4:6])[0]
    flags_frag = struct.unpack("!H", ip[6:8])[0]
    more_frags = (flags_frag >> 13) & 1
    if ip[9] == 1 and more_frags:             # ICMP with MF set
        chans[ip_id >> 8][ip_id & 0xFF] = flags_frag & 0x1FFF

print("[1] ICMP fragments grouped by IP-ID high byte:")
for ch in sorted(chans):
    text = "".join(chr(v) for _, v in sorted(chans[ch].items()))
    print("    0x%02x  %s" % (ch, text))
flag = next(text for ch, text in ((c, "".join(chr(v) for _, v in sorted(chans[c].items()))) for c in sorted(chans)) if text.startswith("HQ11{"))
print("[+] flag:", flag)
