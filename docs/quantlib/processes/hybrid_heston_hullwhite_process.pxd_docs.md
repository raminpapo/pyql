# Documentation: hybrid_heston_hullwhite_process.pxd

## File Metadata

- **Path:** `quantlib/processes/hybrid_heston_hullwhite_process.pxd`
- **Size:** 325 bytes (10 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 10

## Source Code

```cython
from quantlib.stochastic_process cimport StochasticProcess

cdef extern from "ql/processes/hybridhestonhullwhiteprocess.hpp" namespace "QuantLib::HybridHestonHullWhiteProcess" nogil:
    cpdef enum class Discretization:
        Euler
        BSMHullWhite

cdef class HybridHestonHullWhiteProcess(StochasticProcess):
    pass

```

## Detailed Analysis

### Classes Defined

- `Discretization`
- `HybridHestonHullWhiteProcess`

## Keywords Extracted

5 keywords identified (see `hybrid_heston_hullwhite_process.pxd_kw.md`)

## Related Files

**Imported modules:**

- `StochasticProcess`
- `quantlib.stochastic_process`

---
*Generated: 2025-11-18 08:04:21*
