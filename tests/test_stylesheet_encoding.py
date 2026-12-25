import os
import subprocess
import sys

import pytest

FOOTER = 'Footer: \u00a9 caf\u00e9 \u2013 \u201d'
SCRIPT = """
import sys
from rst2pdf import createpdf

style = createpdf.sty.StyleSheet([]).readStyle(sys.argv[1])
print(ascii(style['pageTemplates']['mainPage']['defaultFooter']))
"""


@pytest.mark.parametrize(
    'name, content',
    [
        ('utf8.yaml', 'pageTemplates:\n  mainPage:\n    defaultFooter: "%s"\n'),
        ('utf8.style', '{"pageTemplates": {"mainPage": {"defaultFooter": "%s"}}}'),
    ],
    ids=['yaml', 'rson'],
)
def test_stylesheet_is_read_as_utf8(tmp_path, name, content):
    stylesheet = tmp_path / name
    stylesheet.write_text(content % FOOTER, encoding='utf-8')

    # Run without UTF-8 as the default encoding, as is usual on Windows.
    env = {**os.environ, 'LC_ALL': 'C', 'PYTHONCOERCECLOCALE': '0', 'PYTHONUTF8': '0'}
    result = subprocess.run(
        [sys.executable, '-c', SCRIPT, str(stylesheet)],
        env=env,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == ascii(FOOTER)
