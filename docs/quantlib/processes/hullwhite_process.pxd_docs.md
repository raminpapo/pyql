# Documentation: hullwhite_process.pxd

## File Metadata

- **Path:** `quantlib/processes/hullwhite_process.pxd`
- **Size:** 252 bytes (9 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 2
- Lines of code: 9

## Source Code

```cython
from quantlib.stochastic_process cimport StochasticProcess1D
from .forwardmeasureprocess cimport ForwardMeasureProcess1D

cdef class HullWhiteProcess(StochasticProcess1D):
    pass

cdef class HullWhiteForwardProcess(ForwardMeasureProcess1D):
    pass

```

## Detailed Analysis

### Classes Defined

- `HullWhiteProcess`
- `HullWhiteForwardProcess`

## Keywords Extracted

3 keywords identified (see `hullwhite_process.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.forwardmeasureprocess`
- `ForwardMeasureProcess1D`
- `StochasticProcess1D`
- `quantlib.stochastic_process`

---
*Generated: 2025-11-18 08:04:21*
