# Documentation: interpolated_zero_inflation_curve.pxd

## File Metadata

- **Path:** `quantlib/termstructures/inflation/interpolated_zero_inflation_curve.pxd`
- **Size:** 364 bytes (11 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 11

## Source Code

```cython
from quantlib.termstructures.inflation_term_structure cimport ZeroInflationTermStructure

cpdef enum Interpolator:
    Linear
    LogLinear
    BackwardFlat

cdef class InterpolatedZeroInflationCurve(ZeroInflationTermStructure):
    cdef readonly Interpolator _trait # needed so that we can query
                                      # the original template type

```

## Detailed Analysis

### Classes Defined

- `InterpolatedZeroInflationCurve`

## Keywords Extracted

4 keywords identified (see `interpolated_zero_inflation_curve.pxd_kw.md`)

## Related Files

**Imported modules:**

- `ZeroInflationTermStructure`
- `quantlib.termstructures.inflation_term_structure`

---
*Generated: 2025-11-18 08:04:21*
