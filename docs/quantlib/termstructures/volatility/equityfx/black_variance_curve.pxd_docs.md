# Documentation: black_variance_curve.pxd

## File Metadata

- **Path:** `quantlib/termstructures/volatility/equityfx/black_variance_curve.pxd`
- **Size:** 226 bytes (6 lines)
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
from .black_vol_term_structure cimport BlackVarianceTermStructure
from . cimport _black_variance_curve as _bvc

cdef class BlackVarianceCurve(BlackVarianceTermStructure):
    cdef inline _bvc.BlackVarianceCurve* get_bvc(self)

```

## Detailed Analysis

### Classes Defined

- `BlackVarianceCurve`

## Keywords Extracted

3 keywords identified (see `black_variance_curve.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `.black_vol_term_structure`
- `BlackVarianceTermStructure`
- `_black_variance_curve`

---
*Generated: 2025-11-18 08:04:21*
