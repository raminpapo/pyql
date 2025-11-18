# Documentation: stochastic_process.pyx

## File Metadata

- **Path:** `quantlib/stochastic_process.pyx`
- **Size:** 894 bytes (30 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 10
- Lines of code: 30

## Source Code

```cython
include 'types.pxi'

cdef class StochasticProcess:
    def size(self):
        return self._thisptr.get().size()

    def factors(self):
        return self._thisptr.get().factors()

cdef class StochasticProcess1D(StochasticProcess):

    def drift(self, Time t, Real x):
        return _get_StochasticProcess1D(self).drift(t, x)

    def diffusion(self, Time t, Real x):
        return _get_StochasticProcess1D(self).diffusion(t, x)

    def expectation(self, Time t0, Real x0, Time dt):
        return _get_StochasticProcess1D(self).expectation(t0, x0, dt)

    def std_deviation(self, Time t0, Real x0, Time dt):
        return _get_StochasticProcess1D(self).stdDeviation(t0, x0, dt)

    def variance(self, Time t0, Real x0, Time dt):
        return _get_StochasticProcess1D(self).stdDeviation(t0, x0, dt)

    @property
    def x0(self):
        return _get_StochasticProcess1D(self).x0()

```

## Detailed Analysis

### Classes Defined

- `StochasticProcess`
- `StochasticProcess1D`

### Functions/Methods

- `size()`
- `factors()`
- `drift()`
- `diffusion()`
- `expectation()`
- `std_deviation()`
- `variance()`
- `x0()`

## Keywords Extracted

11 keywords identified (see `stochastic_process.pyx_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
