# Documentation: black_scholes_process.pxd

## File Metadata

- **Path:** `quantlib/processes/black_scholes_process.pxd`
- **Size:** 137 bytes (7 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 1
- Lines of code: 7

## Source Code

```cython
from quantlib.stochastic_process cimport StochasticProcess1D

cdef class GeneralizedBlackScholesProcess(StochasticProcess1D):
    pass



```

## Detailed Analysis

### Classes Defined

- `GeneralizedBlackScholesProcess`

## Keywords Extracted

2 keywords identified (see `black_scholes_process.pxd_kw.md`)

## Related Files

**Imported modules:**

- `StochasticProcess1D`
- `quantlib.stochastic_process`

---
*Generated: 2025-11-18 08:04:21*
