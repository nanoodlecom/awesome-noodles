"""Offline request check plus independent measurements on the saved prints."""

from pathlib import Path
import sys

from PIL import Image, ImageDraw

from recipe_validation import MockNanoGPT, Workflow, graph_path, image_response, read_graph

GRAPH = graph_path("kanizsa-check")
SAMPLES = Path(GRAPH).resolve().parents[1] / 'evidence' / 'kanizsa-check'
sys.path.insert(0, str(SAMPLES))
from measure import measure


def check_graph():
    nodes = {node['id']: node['fields'] for node in read_graph(GRAPH)['nodes']}
    default = nodes['setting']['text']
    second = (SAMPLES / 'small-orange.txt').read_text(encoding='utf-8')
    assert second != default
    # The picture here tests the wire only. Geometry checks use real samples.
    pixel = 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=='
    with MockNanoGPT() as mock:
        endpoint = '/v1/images/generations'
        mock.script('POST', endpoint, [image_response(b64_list=[pixel]) for _ in range(2)])
        wf = Workflow.load(GRAPH, base_url=mock.base_url, api_key='test-key')
        assert not wf.warnings, wf.warnings
        for inputs in ({}, {'Sticker design': second}):
            result = wf.run(inputs)
            assert not result.errors, result.errors
            assert set(result.outputs) == {'Floating square', 'paint'}
        sent = mock.requests_to(endpoint)
        assert len(sent) == 2
        for request, design in zip(sent, (default, second)):
            assert request.json['model'] == 'meta/muse-image-2'
            assert request.json['size'] == '1:1' and request.json['n'] == 1
            assert request.json['prompt'] == nodes['layout']['text'] + '\n' + design


def check_measurements():
    # On a known square, printed edges or ink on the paper must fail even
    # when all four missing quarters line up.
    sheet = Image.new('RGB', (640, 640), 'white')
    draw = ImageDraw.Draw(sheet)
    for x in (176, 464):
        for y in (176, 464):
            draw.ellipse((x - 110, y - 110, x + 110, y + 110), fill='navy')
    assert measure(sheet)['notches'] == 0
    draw.rectangle((176, 176, 464, 464), fill='white')
    assert measure(sheet)['passes']
    for color, box in (('gainsboro', (176, 176, 464, 464)), ('gray', (275, 175, 365, 177)),
                       ('navy', (176, 176, 235, 235))):
        broken = sheet.copy()
        ImageDraw.Draw(broken).rectangle(box, fill=color)
        assert not measure(broken)['passes']
    for name, valid in (('first', True), ('overlay', False), ('night', True),
                        ('orange', False), ('small-orange', True), ('fern', True)):
        with Image.open(SAMPLES / (name + '.webp')) as print_image:
            result = measure(print_image)
            assert result['passes'] == valid, (name, result)
            if valid:
                assert result['min_gap_pure_white_pct'] == 100
                if name == 'fern':
                    assert result['center_pure_white_pct'] < 95  # Faint shadow.
                else:
                    assert result['center_pure_white_pct'] > 99.9
            print(name, result)
    with Image.open(SAMPLES / 'turned.png') as control:
        result = measure(control)
        assert result['disks'] == 4 and result['notches'] == result['sides'] == 0
        assert not result['passes']


if __name__ == '__main__':
    check_graph()
    check_measurements()
