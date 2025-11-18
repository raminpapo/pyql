# Documentation: flat_hazard_rate.pxd

## File Metadata

- **Path:** `quantlib/termstructures/credit/flat_hazard_rate.pxd`
- **Size:** 162 bytes (5 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 1
- Lines of code: 5

## Source Code

```cython
from quantlib.termstructures.default_term_structure cimport DefaultProbabilityTermStructure

cdef class FlatHazardRate(DefaultProbabilityTermStructure):
    pass

```

## Detailed Analysis

### Classes Defined

- `FlatHazardRate`

## Keywords Extracted

2 keywords identified (see `flat_hazard_rate.pxd_kw.md`)

## Related Files

**Imported modules:**

- `DefaultProbabilityTermStructure`
- `quantlib.termstructures.default_term_structure`

---
*Generated: 2025-11-18 08:04:21*
