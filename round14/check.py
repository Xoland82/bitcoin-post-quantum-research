"""Synthetic canonical authorization record. Not Bitcoin wire format or cryptography."""
from itertools import product
import json, sys

# One input, one or two ordered outputs, two fixed algorithm slots.
# Identifiers are synthetic tokens, not addresses or public keys.
DOMAIN = b'PQ-TOY\x01'

def uint(n):
    if type(n) is not int or not 0 <= n <= 65535:
        raise ValueError('integer range')
    return n.to_bytes(2, 'big')

def token(x):
    if type(x) is not bytes or not 1 <= len(x) <= 8:
        raise ValueError('token range')
    return bytes([len(x)]) + x

def encode(x):
    chain, epoch, outpoint, value, keys, seq, outputs, lock = x
    if chain not in (b'A', b'B') or epoch not in (1, 2):
        raise ValueError('context')
    if len(keys) != 2 or keys[0] == keys[1]:
        raise ValueError('key slots')
    if not 1 <= len(outputs) <= 2 or any(v <= 0 for _, v in outputs):
        raise ValueError('outputs')
    if sum(v for _, v in outputs) > value:
        raise ValueError('value conservation')
    return (DOMAIN + token(chain) + uint(epoch) + token(outpoint) + uint(value)
            + b'\x01' + token(keys[0]) + b'\x02' + token(keys[1]) + uint(seq)
            + bytes([len(outputs)]) + b''.join(token(d)+uint(v) for d,v in outputs)
            + uint(lock))

def decode(raw):
    if not raw.startswith(DOMAIN):
        raise ValueError('domain')
    pos = len(DOMAIN)
    def take(n):
        nonlocal pos
        if pos+n > len(raw):
            raise ValueError('truncated')
        v = raw[pos:pos+n]; pos += n
        return v
    def u(): return int.from_bytes(take(2), 'big')
    def t():
        n = take(1)[0]
        if not 1 <= n <= 8: raise ValueError('token range')
        return take(n)
    chain, epoch, op, value = t(), u(), t(), u()
    if take(1) != b'\x01': raise ValueError('algorithm slot 1')
    k1 = t()
    if take(1) != b'\x02': raise ValueError('algorithm slot 2')
    k2, seq, count = t(), u(), take(1)[0]
    if count not in (1,2): raise ValueError('output count')
    outputs = tuple((t(),u()) for _ in range(count))
    x = (chain,epoch,op,value,(k1,k2),seq,outputs,u())
    if pos != len(raw) or encode(x) != raw:
        raise ValueError('noncanonical')
    return x

def context_ok(x, trusted):
    # Trusted view is supplied separately; equality is not authentication.
    return x[:5] == trusted

def rejects(raw):
    try: decode(raw)
    except ValueError: return True
    return False

def run():
    intents = list(product((b'A',b'B'),(1,2),(b'x',b'xy'),(10,11),
        ((b'a',b'bc'),(b'ab',b'c')),(0,1),
        (((b'r',6),),((b'r',3),(b's',3)),((b's',3),(b'r',3))),(0,1)))
    encoded = [encode(x) for x in intents]
    assert len(set(encoded)) == len(intents)
    truncations = trailing = 0
    for x,raw in zip(intents,encoded):
        assert decode(raw) == x
        for i in range(len(raw)):
            assert rejects(raw[:i]); truncations += 1
        for suffix in (b'\x00',b'\xff'):
            assert rejects(raw+suffix); trailing += 1
    context_comparisons = binding_comparisons = 0
    for x,raw in zip(intents,encoded):
        for y,other in zip(intents,encoded):
            assert context_ok(decode(other),x[:5]) == (y[:5]==x[:5])
            assert (raw==other) == (x==y)
            context_comparisons += 1; binding_comparisons += 1
    # Negative controls: ambiguous unframed tokens versus framed records;
    # valid encoding cannot by itself establish the trusted context.
    assert b'a'+b'bc' == b'ab'+b'c'
    assert token(b'a')+token(b'bc') != token(b'ab')+token(b'c')
    assert not context_ok(intents[-1],intents[0][:5])
    invalid = 0
    x = list(intents[0])
    for index,bad in ((0,b'C'),(1,3),(3,5),(4,(b'a',b'a')),(5,-1),(6,()),(6,((b'r',0),)),(7,65536)):
        y=x.copy(); y[index]=bad
        try: encode(tuple(y))
        except ValueError: invalid += 1
        else: raise AssertionError('invalid record accepted')
    return dict(python=sys.version.split()[0],scope='synthetic one-input canonical records; no Bitcoin serialization or cryptography',intents=len(intents),distinct_encodings=len(set(encoded)),roundtrips=len(intents),truncated_records_rejected=truncations,trailing_records_rejected=trailing,context_comparisons=context_comparisons,binding_comparisons=binding_comparisons,invalid_semantic_records_rejected=invalid,mismatches=0)

if __name__ == '__main__':
    assert __debug__
    print(json.dumps(run(),indent=2))
