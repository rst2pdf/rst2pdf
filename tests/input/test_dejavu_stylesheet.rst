:Author: Regular text

DejaVu stylesheet test
======================

This PDF renders DejaVu fonts when ``-s dejavu`` is provided on the command line.

Lists
-----

Numbered
^^^^^^^^

1. Some text

  1. Some more text
  2. Some more text

Bullet
^^^^^^


* Some text

  * Some more text
  * Some more text

Definiion
^^^^^^^^^


Term
  Definition with **bold** and *italic* text.


Table
-----

+--------+--------+
| Header | Header |
+========+========+
| Cell   | Cell   |
+--------+--------+

Code
----

The code block has a bold keyword and an italic comment:

.. code-block:: python

   # Italic comment
   return regular

Font text
---------

.. class:: sans-italic

DejaVu Sans, italic: the quick brown fox jumps over the lazy dog.

.. class:: sans-bold-italic

DejaVu Sans, bold italic: the quick brown fox jumps over the lazy dog.

.. class:: mono-bold-italic

DejaVu Sans Mono, bold italic: the quick brown fox jumps over the lazy dog.

.. class:: serif

DejaVu Serif, regular: the quick brown fox jumps over the lazy dog.

.. class:: serif-bold

DejaVu Serif, bold: the quick brown fox jumps over the lazy dog.

.. class:: serif-italic

DejaVu Serif, italic: the quick brown fox jumps over the lazy dog.

.. class:: serif-bold-italic

DejaVu Serif, bold italic: the quick brown fox jumps over the lazy dog.
