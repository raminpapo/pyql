# Documentation: discount_curve.pxd.in

## File Metadata

- **Path:** `quantlib/termstructures/yields/discount_curve.pxd.in`
- **Size:** 358 bytes (10 lines)
- **Language:** text
- **Extension:** `.in`

## Overview

This is a text source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 2
- Lines of code: 10

## Source Code

```text
from ..yield_term_structure cimport YieldTermStructure
cimport quantlib.math._interpolations as intpl
from . cimport _discount_curve as _dc

{{for I in ["Linear", "LogLinear", "BackwardFlat", "Cubic"]}}
cdef class {{I}}InterpolatedDiscountCurve(YieldTermStructure):
    cdef _dc.InterpolatedDiscountCurve[intpl.{{I}}]* curve(self) noexcept nogil

{{endfor}}

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

2 keywords identified (see `discount_curve.pxd.in_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `..yield_term_structure`
- `YieldTermStructure`
- `_discount_curve`
- `quantlib.math._interpolations`

---
*Generated: 2025-11-18 08:04:21*
