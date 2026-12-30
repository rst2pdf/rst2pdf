Equations wrapped across source lines
=====================================

Split fraction across multiple lines
-------------------------------------

The equation starts on the directive line, with the denominator on the following line.

.. math:: \Delta\varepsilon_{X} = \frac   { E_{m} \Delta\varepsilon^{sh}_{m} \left(1-V_{f}\right) }
                                    { E^{XX}_{f}V_{f}+E_{m}\left(1-V_{f}\right) }

The equation starts below the directive, with the numerator and denominator on
separate lines.

.. math::
   \Delta\varepsilon_{X} = \frac
   { E_{m} \Delta\varepsilon^{sh}_{m} \left(1-V_{f}\right) }
   { E^{XX}_{f}V_{f}+E_{m}\left(1-V_{f}\right) }

Continuation across several lines
---------------------------------

The expression continues across several source lines.

.. math::

   \Delta\varepsilon_{Y} = \Delta\varepsilon_{Z}
   = \left(1+\nu_{m}\right)\Delta\varepsilon^{sh}_{m}\left(1-V_{f}\right)
   - \Delta\varepsilon_{X}
   \left(\nu^{XY}_{f}V_{f}+\nu_{m}\left(1-V_{f}\right)\right)

Nested expressions
------------------

The square root spans a source line break inside the fraction.

.. math::

   x = \frac{-b \pm \sqrt{b^2
       - 4ac}}{2a}

Separate equations
------------------

A blank line separates the two identities. Each identity wraps after the equals sign.

.. math::

   (a + b)^2 =
   a^2 + 2ab + b^2

   (a - b)^2 =
   a^2 - 2ab + b^2
