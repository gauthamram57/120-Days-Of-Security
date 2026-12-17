import re, base64, json, string
text=open('cache_export_5D40cD11CA.txt').read()
recs=re.findall(r'KEY:\s+"([^"]+)"\s*\nVALUE:\s+"((?:[^"\\]|\\.)*)"', text)
sessions=[]
for k,v in recs:
    if k.startswith('session:'):
        b64=v.split('seal:v1:',1)[1]
        try: raw=base64.b64decode(b64)
        except Exception as e: print('b64err',k,e); continue
        sessions.append((k,raw))
print('sessions',len(sessions))
alpha=set((string.ascii_letters+string.digits+'+/=').encode())
# For each key length, intersect possible key bytes per position.
valid=[]
for L in range(1,65):
    positions=[]
    ok=True
    for j in range(L):
        cand=set(range(256))
        for k,raw in sessions:
            if j < len(raw):
                c=raw[j]
                # key byte must make plaintext byte valid
                cand &= {k for k in range(256) if (c^k) in alpha}
                if not cand:
                    ok=False; break
        if not ok: break
        positions.append(cand)
    if ok:
        # pick first candidate per position, but check combinations if multiple
        # try to derive a key and validate plaintext base64
        import itertools
        # limit combinations
        combos=list(itertools.product(*[sorted(p) for p in positions]))
        for key in combos[:10000]:
            key=bytes(key)
            good=True
            plains=[]
            for k,raw in sessions:
                pt=bytes(c^key[i%len(key)] for i,c in enumerate(raw))
                try:
                    if any(ch not in alpha for ch in pt): good=False; break
                    # require valid base64 decode
                    base64.b64decode(pt+b'='*(-len(pt)%4), validate=True)
                except Exception:
                    good=False; break
                plains.append(pt)
            if good:
                valid.append((L,key,plains[0]))
                print('VALID L',L,'key',key.hex(),'sample',plains[0][:120])
                break
        # if we found a valid key for this L, stop at smallest
        if valid:
            break
print('done, valid count',len(valid))
