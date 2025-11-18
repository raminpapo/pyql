# Documentation: _forwardmeasureprocess.pxd

## File Metadata

- **Path:** `quantlib/processes/_forwardmeasureprocess.pxd`
- **Size:** 487 bytes (12 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 12

## Source Code

```cython
from quantlib.types cimport Time
from .._stochastic_process cimport StochasticProcess, StochasticProcess1D

cdef extern from 'ql/processes/forwardmeasureprocess.hpp' namespace 'QuantLib' nogil:
    cdef cppclass ForwardMeasureProcess(StochasticProcess):
        void setForwardMeasureTime(Time)
        Time getForwardMeasureTime() const

    cdef cppclass ForwardMeasureProcess1D(StochasticProcess1D):
        void setForwardMeasureTime(Time)
        Time getForwardMeasureTime() const

```

## Detailed Analysis

### Classes Defined

- `ForwardMeasureProcess`
- `ForwardMeasureProcess1D`

## Keywords Extracted

4 keywords identified (see `_forwardmeasureprocess.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.._stochastic_process`
- `StochasticProcess`
- `Time`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
