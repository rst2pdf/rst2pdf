import shutil
import subprocess
from pathlib import Path

import pymupdf


def test_shared_decorations_resolve_images_at_their_definition(tmp_path):
    images = Path(__file__).parent / 'input' / 'images'
    manual = tmp_path / 'manual'
    shared = tmp_path / 'shared'
    manual.mkdir()
    shared.mkdir()
    shutil.copyfile(images / 'biohazard.png', manual / 'logo.png')
    shutil.copyfile(images / 'title.png', shared / 'logo.png')
    (manual / 'main.rst').write_text(
        'Paragraph with |logo|.\n\n.. |logo| image:: logo.png\n', encoding='utf-8'
    )
    (shared / 'header.rst').write_text(
        '.. image:: logo.png\n   :width: 36pt\n', encoding='utf-8'
    )
    (shared / 'footer.rst').write_text('.. footer:: |logo|\n', encoding='utf-8')

    subprocess.run(
        [
            'rst2pdf',
            'manual/main.rst',
            '--header-file=shared/header.rst',
            '--footer-file=shared/footer.rst',
            '-o',
            'out.pdf',
        ],
        cwd=tmp_path,
        check=True,
    )

    with pymupdf.open(tmp_path / 'out.pdf') as pdf:
        # In page order: the shared header, the paragraph and the footer.
        entries = sorted(pdf[0].get_image_info(), key=lambda im: im['bbox'][1])
        assert [(im['width'], im['height']) for im in entries] == [
            (516, 49),
            (16, 16),
            (16, 16),
        ]
