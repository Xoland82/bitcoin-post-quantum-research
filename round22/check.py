"""Synthetic C0 policy record and digest fixture; no real keys or signatures."""
from itertools import product
import hashlib, json, sys

PREFIX = b'BTC-PQ-C0\x01'
SLOTS = ((0,1,1952),(1,1,1952),(2,2,48),(3,2,48))
MODES = (1,2,3)  # single, diagonal, all-cross; distinct policy identities

def encode(mode, keys):
    if mode not in MODES or len(keys) != 4:
        raise ValueError('policy')
    if keys[0] == keys[1] or keys[2] == keys[3]:
        raise ValueError('duplicate within family')
    out = PREFIX + bytes([mode])
    for (slot,alg,n),key in zip(SLOTS,keys):
        if type(key) is not bytes or len(key) != n:
            raise ValueError('key shape')
        out += bytes([slot,alg]) + n.to_bytes(2,'big') + key
    return out

def decode(raw):
    if not raw.startswith(PREFIX) or len(raw) != len(PREFIX)+1+4016:
        raise ValueError('shape')
    mode = raw[len(PREFIX)]; pos = len(PREFIX)+1; keys = []
    for slot,alg,n in SLOTS:
        if raw[pos:pos+4] != bytes([slot,alg])+n.to_bytes(2,'big'):
            raise ValueError('slot header')
        keys.append(raw[pos+4:pos+4+n]); pos += 4+n
    keys = tuple(keys)
    if encode(mode,keys) != raw:
        raise ValueError('canonical')
    return mode,keys

def digest(raw):
    return hashlib.sha384(b'C0-policy/SHA384\x00'+raw).digest() + hashlib.shake_256(b'C0-policy/SHAKE256\x00'+raw).digest(48)

def rejects(raw):
    try: decode(raw)
    except ValueError: return True
    return False

def run():
    # Distinct repeated-byte placeholders, not actual algorithm public keys.
    pool_a = tuple(bytes([i])*1952 for i in range(1,4))
    pool_b = tuple(bytes([i])*48 for i in range(4,7))
    records = [(m,(a,b,c,d)) for m,a,b,c,d in product(MODES,pool_a,pool_a,pool_b,pool_b) if a!=b and c!=d]
    enc = [encode(*x) for x in records]
    commits = [digest(x) for x in enc]
    assert len(set(enc)) == len(records)
    assert len(set(commits)) == len(records)  # fixture observation only
    comparisons = mutations = 0
    for i,raw in enumerate(enc):
        assert decode(raw) == records[i]
        for j,other in enumerate(enc):
            assert (raw==other) == (records[i]==records[j])
            comparisons += 1
        # All prefix lengths; two suffixes; alter each fixed slot header byte.
        for k in range(len(raw)):
            assert rejects(raw[:k]); mutations += 1
        for suffix in (b'\x00',b'\xff'):
            assert rejects(raw+suffix); mutations += 1
        pos = len(PREFIX)+1
        for _,_,n in SLOTS:
            for k in range(pos,pos+4):
                assert rejects(raw[:k]+bytes([raw[k]^128])+raw[k+1:]); mutations += 1
            pos += 4+n
        assert rejects(raw[:len(PREFIX)]+b'\xff'+raw[len(PREFIX)+1:]); mutations += 1
    # An opening that changes one policy field no longer matches the fixture digest.
    assert digest(enc[0]) != digest(enc[-1])
    return dict(python=sys.version.split()[0],scope='synthetic policy encoding and digest fixtures; no real keys, signatures or Bitcoin consensus',records=len(records),record_bytes=len(enc[0]),commitment_bytes=len(commits[0]),distinct_encodings=len(set(enc)),distinct_fixture_digests=len(set(commits)),ordered_encoding_comparisons=comparisons,malformed_records_rejected=mutations,mismatches=0)

if __name__ == '__main__':
    assert __debug__
    print(json.dumps(run(),indent=2))
