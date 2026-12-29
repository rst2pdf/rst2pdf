import pytest

from rst2pdf.createpdf import main


def test_main_writes_pdf_and_exits_with_zero(tmp_path):
    source = tmp_path / 'input.rst'
    source.write_text('Hello\n=====\n\nWorld.\n', encoding='utf-8')
    output = tmp_path / 'output.pdf'

    with pytest.raises(SystemExit) as exc_info:
        main([str(source), '-o', str(output)])

    assert exc_info.value.code == 0
    assert output.read_bytes().startswith(b'%PDF')


def test_main_exits_with_error_for_missing_input(tmp_path):
    source = tmp_path / 'missing.rst'
    output = tmp_path / 'output.pdf'

    with pytest.raises(SystemExit) as exc_info:
        main([str(source), '-o', str(output)])

    # sys.exit() and sys.exit(None) also mean success
    assert exc_info.value.code not in (0, None)
    assert not output.exists()
