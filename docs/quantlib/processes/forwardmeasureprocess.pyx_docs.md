# Documentation: forwardmeasureprocess.pyx

## File Metadata

- **Path:** `quantlib/processes/forwardmeasureprocess.pyx`
- **Size:** 801 bytes (23 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 6
- Lines of code: 23

## Source Code

```cython
from quantlib.types cimport Time
from . cimport _forwardmeasureprocess as _fmp

cdef class ForwardMeasureProcess(StochasticProcess):

    @property
    def forward_measure_time(self):
        return (<_fmp.ForwardMeasureProcess*>self._thisptr.get()).getForwardMeasureTime()

    @forward_measure_time.setter
    def forward_measure_time(self, Time t):
        (<_fmp.ForwardMeasureProcess*>self._thisptr.get()).setForwardMeasureTime(t)

cdef class ForwardMeasureProcess1D(StochasticProcess1D):

    @property
    def forward_measure_time(self):
        return (<_fmp.ForwardMeasureProcess1D*>self._thisptr.get()).getForwardMeasureTime()

    @forward_measure_time.setter
    def forward_measure_time(self, Time t):
        (<_fmp.ForwardMeasureProcess1D*>self._thisptr.get()).setForwardMeasureTime(t)

```

## Detailed Analysis

### Classes Defined

- `ForwardMeasureProcess`
- `ForwardMeasureProcess1D`

### Functions/Methods

- `forward_measure_time()`
- `forward_measure_time()`
- `forward_measure_time()`
- `forward_measure_time()`

## Keywords Extracted

4 keywords identified (see `forwardmeasureprocess.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Time`
- `_forwardmeasureprocess`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
