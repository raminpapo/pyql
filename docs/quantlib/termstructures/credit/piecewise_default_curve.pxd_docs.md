# Documentation: piecewise_default_curve.pxd

## File Metadata

- **Path:** `quantlib/termstructures/credit/piecewise_default_curve.pxd`
- **Size:** 379 bytes (16 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 5
- Lines of code: 16

## Source Code

```cython
from ..default_term_structure cimport DefaultProbabilityTermStructure

cdef enum Interpolator:
    Linear
    LogLinear
    BackwardFlat

cdef enum ProbabilityTrait:
    HazardRate
    DefaultDensity
    SurvivalProbability

cdef class PiecewiseDefaultCurve(DefaultProbabilityTermStructure):
    cdef readonly ProbabilityTrait _trait
    cdef readonly Interpolator _interpolator

```

## Detailed Analysis

### Classes Defined

- `PiecewiseDefaultCurve`

## Keywords Extracted

4 keywords identified (see `piecewise_default_curve.pxd_kw.md`)

## Related Files

**Imported modules:**

- `..default_term_structure`
- `DefaultProbabilityTermStructure`

---
*Generated: 2025-11-18 08:04:21*
