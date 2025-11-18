# Documentation: gsr.pyx

## File Metadata

- **Path:** `quantlib/models/shortrate/onefactormodels/gsr.pyx`
- **Size:** 320 bytes (8 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 8

## Source Code

```cython
from quantlib.types cimport Real
from libcpp.vector cimport vector
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure

cdef class Gsr(Gaussian1dModel):
    def __init__(self, HandleYieldTermStructure h, vol_step_date, vector[Real] volatilities, Real reversion, Real T=60.0):
        pass

```

## Detailed Analysis

### Classes Defined

- `Gsr`

### Functions/Methods

- `__init__()`

## Keywords Extracted

3 keywords identified (see `gsr.pyx_kw.md`)

## Related Files

**Imported modules:**

- `HandleYieldTermStructure`
- `Real`
- `libcpp.vector`
- `quantlib.termstructures.yield_term_structure`
- `quantlib.types`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
