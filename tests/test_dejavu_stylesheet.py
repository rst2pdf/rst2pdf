from pathlib import Path

from rst2pdf import createpdf

FONTS_DIR = str(Path(__file__).resolve().parent / 'input')

EXPECTED_ALIASES = {
    'fontSans': 'DejaVu Sans',
    'fontSansBold': 'DejaVu Sans Bold',
    'fontSansItalic': 'DejaVu Sans Oblique',
    'fontSansBoldItalic': 'DejaVu Sans Bold Oblique',
    'fontSerif': 'DejaVu Serif',
    'fontSerifBold': 'DejaVu Serif Bold',
    'fontSerifItalic': 'DejaVu Serif Italic',
    'fontSerifBoldItalic': 'DejaVu Serif Bold Italic',
    'fontMono': 'DejaVu Sans Mono',
    'fontMonoBold': 'DejaVu Sans Mono Bold',
    'fontMonoItalic': 'DejaVu Sans Mono Oblique',
    'fontMonoBoldItalic': 'DejaVu Sans Mono Bold Oblique',
}


def test_dejavu_stylesheet_defines_all_font_aliases():
    ss = createpdf.sty.StyleSheet(['dejavu'], font_path=[FONTS_DIR])
    for alias, expected in EXPECTED_ALIASES.items():
        assert ss.fontsAlias[alias] == expected
    assert ss['fieldname'].fontName == 'DejaVuSans-Bold'
    assert ss['table-heading'].fontName == 'DejaVuSans-Bold'


def test_dejavu_pdf_does_not_fall_back_to_helvetica_bold(tmp_path):
    rst_text = 'head\n====\n:author: auth\n\nnormal *italic* **bold** ``mono``\n'
    output_pdf = tmp_path / 'dejavu_test.pdf'
    pdf = createpdf.RstToPdf(stylesheets=['dejavu'], font_path=[FONTS_DIR])
    pdf.createPdf(text=rst_text, output=str(output_pdf))

    pdf_bytes = output_pdf.read_bytes()
    assert b'DejaVuSans-Bold' in pdf_bytes
    assert b'Helvetica-Bold' not in pdf_bytes
