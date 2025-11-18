# Documentation: black_variance_surface.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/equityfx/black_variance_surface.pxd`
- **Size:** 416 bytes (14 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 4
- Lines of code: 14

## Source Code

```cython
from .black_vol_term_structure cimport BlackVarianceTermStructure

cdef extern from 'ql/termstructures/volatility/equityfx/blackvariancesurface.hpp' namespace 'QuantLib::BlackVarianceSurface':
    cpdef enum Extrapolation:
        ConstantExtrapolation
        InterpolatorDefaultExtrapolation

cpdef enum Interpolator:
    Bilinear
    Bicubic

cdef class BlackVarianceSurface(BlackVarianceTermStructure):
    pass

```

## Detailed Analysis

### Classes Defined

- `BlackVarianceSurface`

## Keywords Extracted

4 keywords identified (see `black_variance_surface.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.black_vol_term_structure`
- `BlackVarianceTermStructure`

---
*Generated: 2025-11-18 08:04:21*
