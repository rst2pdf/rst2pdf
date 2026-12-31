import subprocess
from pathlib import Path

import pymupdf


def test_bullet_color(tmp_path):
    # Reference PDF comparisons check text and layout, but not colour.
    output = tmp_path / 'bullets.pdf'
    subprocess.run(
        [
            'rst2pdf',
            '--disable-splittables',
            '-s',
            'test_custom_bullet.yaml',
            'test_custom_bullet.rst',
            '-o',
            str(output),
        ],
        cwd=Path(__file__).parent / 'input',
        check=True,
    )
    with pymupdf.open(output) as pdf:
        coloured_text = [
            (span['text'].strip(), span['color'])
            for block in pdf[0].get_text('dict')['blocks']
            for line in block.get('lines', [])
            for span in line['spans']
            if span['color'] and span['text'].strip()
        ]

    assert coloured_text == [
        ('x', 0xCC3300),
        ('x', 0xCC3300),
        ('1.', 0xCC3300),
        ('2.', 0xCC3300),
        ('•', 0x006699),
        ('x', 0xCC3300),
    ]
