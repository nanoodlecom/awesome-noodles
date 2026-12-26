#!/usr/bin/env python3
"""Exercise the real graph with one mock sound-effect response and known pulses."""

from array import array
import io
import sys
import wave

from recipe_validation import ROOT, MockNanoGPT, Workflow, graph_path, read_graph
from tests.harness import binary_response

sys.path.insert(0, str(ROOT / 'evidence' / 'echo-check'))
from bounce import render
from measure import pcm, score

GRAPH = graph_path('echo-check')
g = read_graph(GRAPH)
nodes = {n['id']: n for n in g['nodes']}
ref = nodes['paint']['fields']
source = nodes['setting']['fields']['text']
assert ref['model'] == 'elevenlabs/sound-effects/v3'


def pulse(times=(50, 550, 1050, 1550), levels=(9000, 5400, 3240, 1944)):
    data = [0] * 32000
    for ms, amplitude in zip(times, levels):
        data[ms * 16] = amplitude
    return data


samples = pulse()
assert score(samples)['passed'] == 4
assert score([0] * len(samples))['passed'] == 0
assert score(pulse(times=(100,)))['passed'] == 1
assert score(pulse(times=(100, 300, 600, 1800)))['passed'] == 3
assert not score(pulse(levels=(9000, 5400, 5400, 1944)))['checks']['falling_levels']
assert not score(pulse(times=(400, 900, 1400, 1900)))['checks']['quiet_tail']
assert not score(pulse(times=(50, 400, 750, 1100, 1450), levels=(8000, 6000, 4000, 2000, 1000)))['checks']['four_attacks']
# A quiet frame inside a continuous sound must not reset the attack counter.
wash = [1000] * 16000
wash[8000:8080] = [0] * 80
assert len(score(wash)['attacks_ms']) == 1

impulse = array('h', [10000] + [0] * 7000)
echo = render(impulse)
assert [(i, x) for i, x in enumerate(echo) if x] == [
    (2205, 10000), (24255, 6000), (46305, 3600), (68355, 2160)]
assert render(impulse, 250, 0.5)[2205 + 11025] == 5000

raw = array('h', samples)
if sys.byteorder == 'big':
    raw.byteswap()
file = io.BytesIO()
with wave.open(file, 'wb') as w:
    w.setparams((1, 2, 16000, 0, 'NONE', ''))
    w.writeframes(raw.tobytes())

with MockNanoGPT() as mock:
    endpoint = '/api/v1/audio/speech'
    mock.script('POST', endpoint, [binary_response(file.getvalue(), 'audio/wav') for _ in range(2)])
    wf = Workflow.load(GRAPH, base_url=mock.base_url, api_key='test-key')
    assert not wf.warnings, wf.warnings
    for effect in (source, 'short high-pitched arcade laser zaps'):
        result = wf.run({} if effect == source else {'setting.text': effect})
        assert not result.errors, result.errors
        assert {'Full cue', 'First hit'}.issubset(result.outputs)
        for node, length in [('hit', 1600), ('cue', 32000)]:
            audio = result.nodes[node].out['audio'].bytes()
            with wave.open(io.BytesIO(audio), 'rb') as wav:
                assert wav.getframerate() == 16000 and wav.getnchannels() == 1
                assert wav.getnframes() == length
                got = array('h', wav.readframes(length))
                if sys.byteorder == 'big':
                    got.byteswap()
                assert len(got) == length
                assert max(abs(x-y) for x,y in zip(got, samples)) <= 1
    requests = mock.requests_to(endpoint)
    assert len(requests) == 2
    for req, effect in zip(requests, (source, 'short high-pitched arcade laser zaps')):
        assert req.json['model'] == ref['model']
        assert req.json['duration'] == float(ref['duration'])
        prompt = req.json['input']
        assert f"Exactly four {effect} at a steady 120 BPM" in prompt
        assert "No music, voices or background." in prompt
        assert len(prompt.encode('utf-16-le')) // 2 <= 450
    assert source not in requests[1].json['input']

# The optional editor graph works locally. Check the saved renders separately
# from the synthetic provider reply and from the Python delay utility.
evidence = ROOT / 'evidence' / 'echo-check'
helper = read_graph(evidence / 'exact.noodle-graph.json')
assert [n['type'] for n in helper['nodes']] == ['comment', 'aupload', 'mixaudio']
mix = helper['nodes'][-1]['fields']
assert mix['mode'] == 'together'
for ix, (when, gain) in enumerate([(0, 100), (0.5, 60), (1, 36), (1.5, 22), (1.8, 0)]):
    suffix = '' if ix == 0 else str(ix + 1)
    assert float(mix['start' + suffix]) == when
    assert float(mix['volume' + suffix]) == gain
    link = helper['links'][ix]
    assert link['from'] == {'node': 'sample', 'port': 'audio'}
    assert link['to'] == {'node': 'echo', 'port': 'audio' + suffix}

for sound in ('block', 'laser'):
    take = score(pcm(evidence / f'{sound}-countdown.wav'))
    assert take['passed'] == 3 and not take['checks']['falling_levels']
    assert len(score(pcm(evidence / f'{sound}-hit.wav'))['attacks_ms']) == 1
    mix_score = score(pcm(evidence / f'{sound}-echo.wav'))
    assert mix_score['passed'] == 4 and mix_score['gaps_ms'] == [500] * 3
    assert abs(mix_score['relative_db'][-1] + 13.2) <= 0.2
print('One request per input, two WAV cuts, pulse checks, delay and both saved mixes passed.')
