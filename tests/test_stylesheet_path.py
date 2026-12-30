import sys
from pathlib import Path

from rst2pdf import createpdf


def test_frozen_application_finds_bundled_styles(tmp_path, monkeypatch):
    # A one-file bundle extracts its data away from the executable.
    bundled = Path(createpdf.sty.__file__).parent / 'styles'
    monkeypatch.setattr(sys, 'frozen', True, raising=False)
    monkeypatch.setattr(sys, 'executable', str(tmp_path / 'app.exe'))
    deps = {'app'}
    paths = [str(bundled)]
    sheet = createpdf.sty.StyleSheet([], style_path=paths, record_dependencies=deps)

    assert paths == [str(bundled)]
    assert str(bundled / 'styles.yaml') in deps
    assert str(bundled / 'default.yaml') in deps
    assert 'base' in sheet.stylesheet
    assert 'pygments-bp' in sheet.stylesheet


def test_bundled_defaults_are_not_shadowed_by_working_directory(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / 'styles.yaml').write_text('linkColor: red\n', encoding='utf-8')
    sheet = createpdf.sty.StyleSheet([])

    assert 'base' in sheet.stylesheet
    assert sheet.linkColor != 'red'
