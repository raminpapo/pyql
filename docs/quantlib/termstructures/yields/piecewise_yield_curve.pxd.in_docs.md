# Documentation: piecewise_yield_curve.pxd.in

## File Metadata

- **Path:** `quantlib/termstructures/yields/piecewise_yield_curve.pxd.in`
- **Size:** 595 bytes (17 lines)
- **Language:** text
- **Extension:** `.in`

## Overview

This is a text source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 3
- Lines of code: 17

## Source Code

```text
from ..yield_term_structure cimport YieldTermStructure
from . cimport _bootstraptraits as _trait
from .bootstraptraits cimport BootstrapTrait as Trait
from . cimport _piecewise_yield_curve as _pyc

cimport quantlib.math._interpolations as intpl


{{py: from itertools import product}}
{{for T, I in product(["Discount", "ZeroYield", "ForwardRate"], ["Linear", "LogLinear", "BackwardFlat", "Cubic"])}}
cdef class {{T}}{{I}}PiecewiseYieldCurve(YieldTermStructure):
    cdef _pyc.PiecewiseYieldCurve[_trait.{{T}}, intpl.{{I}}]* curve(self) noexcept nogil
    cdef readonly Trait trait


{{endfor}}

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

3 keywords identified (see `piecewise_yield_curve.pxd.in_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `..yield_term_structure`
- `.bootstraptraits`
- `BootstrapTrait`
- `YieldTermStructure`
- `_bootstraptraits`
- `_piecewise_yield_curve`
- `itertools`
- `product`
- `quantlib.math._interpolations`

---
*Generated: 2025-11-18 08:04:21*
