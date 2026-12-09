"""Bounded authorization DSL: abstract verified bits, never Bitcoin consensus."""
from itertools import permutations
import json

PAIRS = ('A0&B0', 'A0&B1', 'A1&B0', 'A1&B1')
MAGIC = b'PQ\x01'

def compile_policy(source):
    if not isinstance(source, str) or not source.startswith('require '):
        raise ValueError('grammar')
    terms = source[8:].split('|')
    if len(terms) > 4 or len(set(terms)) != len(terms) or any(t not in PAIRS for t in terms):
        raise ValueError('terms')
    return MAGIC + bytes([sum(1 << PAIRS.index(t) for t in terms)])

def evaluate(code, evidence):
    if len(code) != 4 or code[:3] != MAGIC or not 1 <= code[3] <= 15:
        raise ValueError('bytecode')
    if len(evidence) != 4 or any(type(x) is not bool for x in evidence):
        raise ValueError('evidence')
    # Fixed schedule: four AND clauses, four selector gates, three OR gates.
    a,b,c,d = evidence
    paths = (a & c, a & d, b & c, b & d)
    gates = tuple(v & bool(code[3] & (1 << i)) for i,v in enumerate(paths))
    return gates[0] | gates[1] | gates[2] | gates[3]

def run():
    programs = set(); sources = comparisons = 0
    for n in range(1,5):
        for terms in permutations(PAIRS,n):
            source = 'require ' + '|'.join(terms)
            code = compile_policy(source)
            assert code == compile_policy('require ' + '|'.join(sorted(terms)))
            programs.add(code); sources += 1
            for mask in range(16):
                ev = tuple(bool(mask & (1 << i)) for i in range(4))
                facts = dict(zip(('A0','A1','B0','B1'),ev))
                oracle = any(all(facts[k] for k in t.split('&')) for t in terms)
                accepted = evaluate(code,ev)
                assert accepted == oracle
                assert not accepted or (any(ev[:2]) and any(ev[2:]))
                comparisons += 1
    assert len(programs) == 15
    rejected = 0
    for b in range(256):
        try: evaluate(MAGIC+bytes([b]),(True,)*4)
        except ValueError:
            assert not 1 <= b <= 15; rejected += 1
        else: assert 1 <= b <= 15
    invalid = ('', 'require A0', 'require B0', 'require A0&A1', 'require B0&B1',
               'require A0&B0|A0&B0', 'require true', 'require A0&B0|',
               'require A0&B0\n', 'require A0&B0|B0', 'require A0&B2')
    for s in invalid:
        try: compile_policy(s)
        except ValueError: pass
        else: raise AssertionError('invalid source accepted')
    return dict(scope='finite policy DSL; abstract verified bits only',source_variants=sources,canonical_programs=len(programs),semantic_comparisons=comparisons,invalid_selector_bytes_rejected=rejected,invalid_sources_rejected=len(invalid),bytecode_bytes=4,abstract_boolean_gates=11,mismatches=0)

if __name__ == '__main__':
    assert __debug__
    print(json.dumps(run(),indent=2))
