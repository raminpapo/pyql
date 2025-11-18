# Documentation: piecewise_zero_inflation_curve.pxd

## File Metadata

- **Path:** `quantlib/termstructures/inflation/piecewise_zero_inflation_curve.pxd`
- **Size:** 217 bytes (6 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 6

## Source Code

```cython
from .interpolated_zero_inflation_curve \
    cimport InterpolatedZeroInflationCurve, Interpolator

cdef class PiecewiseZeroInflationCurve(InterpolatedZeroInflationCurve):
    cdef readonly Interpolator _interpolator

```

## Detailed Analysis

### Classes Defined

- `PiecewiseZeroInflationCurve`

## Keywords Extracted

3 keywords identified (see `piecewise_zero_inflation_curve.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.interpolated_zero_inflation_curve`
- `InterpolatedZeroInflationCurve`

---
*Generated: 2025-11-18 08:04:21*
