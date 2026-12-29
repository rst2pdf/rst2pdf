Inline SVG image referenced by URL
==================================

This test is a single page with a remote SVG image rendered twice: once
on its own and once, at half the width, in the "Status" column of the table.

The SVG contains a star with the word "PRETTY!" coming out of it at an angle
with a gap to the right and then the text "TITLEGOESHERE".

The image on its own:

.. image:: https://raw.githubusercontent.com/rst2pdf/rst2pdf/4d867e262230e9f8e20265c9fc8a465591c3a4c1/tests/input/titletemplate.svg
   :width: 12cm

The image in a table, using a substitution:

.. table::
   :widths: 30 70

   =======  ========
   Package  Status
   =======  ========
   example  |status|
   =======  ========

.. |status| image:: https://raw.githubusercontent.com/rst2pdf/rst2pdf/4d867e262230e9f8e20265c9fc8a465591c3a4c1/tests/input/titletemplate.svg
   :width: 6cm
   :target: https://rst2pdf.org/
   :alt: example status
