from docutils import nodes
import pytest
from reportlab.lib import colors
from reportlab.platypus import Paragraph

from rst2pdf.createpdf import RstToPdf


@pytest.mark.parametrize('target', [{'refid': 'warehouse'}, {'refuri': '#warehouse'}])
def test_sphinx_ref_inherits_link_color(tmp_path, target):
    stylesheet = tmp_path / 'custom.yaml'
    stylesheet.write_text('linkColor: blue\n', encoding='utf-8')
    client = RstToPdf(stylesheets=['sphinx', str(stylesheet)])
    label = nodes.inline('', 'Warehouse Requirements', classes=['std', 'std-ref'])
    ref = nodes.reference('', '', label, internal=True, **target)

    markup = client.gen_pdftext(ref)
    paragraph = Paragraph(markup, client.styles['normal'])
    assert paragraph.frags[0].textColor == colors.blue
    assert paragraph.frags[0].link[0][1] == '#warehouse'


def test_sphinx_ref_keeps_explicit_inline_style(tmp_path):
    stylesheet = tmp_path / 'custom.yaml'
    stylesheet.write_text(
        'linkColor: blue\nstyles:\n  std:\n    parent: normal\n    textColor: red\n',
        encoding='utf-8',
    )
    client = RstToPdf(stylesheets=['sphinx', str(stylesheet)])
    label = nodes.inline('', 'Warehouse Requirements', classes=['std', 'std-ref'])
    ref = nodes.reference('', '', label, internal=True, refid='warehouse')

    paragraph = Paragraph(client.gen_pdftext(ref), client.styles['normal'])
    assert paragraph.frags[0].textColor == colors.red
