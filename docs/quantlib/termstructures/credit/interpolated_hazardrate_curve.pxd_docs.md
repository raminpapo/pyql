# Documentation: interpolated_hazardrate_curve.pxd

## File Metadata

- **Path:** `quantlib/termstructures/credit/interpolated_hazardrate_curve.pxd`
- **Size:** 369 bytes (11 lines)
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
from quantlib.termstructures.default_term_structure cimport DefaultProbabilityTermStructure

cpdef enum Interpolator:
    Linear
    LogLinear
    BackwardFlat

cdef class InterpolatedHazardRateCurve(DefaultProbabilityTermStructure):
    cdef readonly Interpolator _trait # needed so that we can query
                                      # the original template type

```

## Detailed Analysis

### Classes Defined

- `InterpolatedHazardRateCurve`

## Keywords Extracted

4 keywords identified (see `interpolated_hazardrate_curve.pxd_kw.md`)

## Related Files

**Imported modules:**

- `DefaultProbabilityTermStructure`
- `quantlib.termstructures.default_term_structure`

---
*Generated: 2025-11-18 08:04:21*
