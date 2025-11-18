# Documentation: forwardmeasureprocess.pxd

## File Metadata

- **Path:** `quantlib/processes/forwardmeasureprocess.pxd`
- **Size:** 203 bytes (8 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 2
- Lines of code: 8

## Source Code

```cython
from ..stochastic_process cimport StochasticProcess, StochasticProcess1D

cdef class ForwardMeasureProcess(StochasticProcess):
    pass

cdef class ForwardMeasureProcess1D(StochasticProcess1D):
    pass

```

## Detailed Analysis

### Classes Defined

- `ForwardMeasureProcess`
- `ForwardMeasureProcess1D`

## Keywords Extracted

3 keywords identified (see `forwardmeasureprocess.pxd_kw.md`)

## Related Files

**Imported modules:**

- `..stochastic_process`
- `StochasticProcess`

---
*Generated: 2025-11-18 08:04:21*
