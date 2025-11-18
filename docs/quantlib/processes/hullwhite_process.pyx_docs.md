# Documentation: hullwhite_process.pyx

## File Metadata

- **Path:** `quantlib/processes/hullwhite_process.pyx`
- **Size:** 1,503 bytes (58 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

Hull-White stochastic process

**Code Statistics:**
- Classes: 2
- Functions/Methods: 9
- Lines of code: 58

## Source Code

```cython
"""Hull-White stochastic process"""
from quantlib.types cimport Real
from .cimport _hullwhite_process as _hw
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure


cdef class HullWhiteProcess(StochasticProcess1D):
    r"""Hull-White process

     a diffusion process for the short rate,
     with mean-reverting stochastic variance.

     .. math::
        dr_t = a(r_t-n) dt + \sigma dW^r_t

     """

    def __init__(self,
       HandleYieldTermStructure risk_free_rate_ts,
       Real a,
       Real sigma):

        self._thisptr.reset(
            new _hw.HullWhiteProcess(
                risk_free_rate_ts.handle,
                a, sigma)
        )

    def __str__(self):
        return 'Hull-White process\na: %f sigma: %f' % \
          (self.a, self.sigma)

    @property
    def a(self):
        return (<_hw.HullWhiteProcess*>self._thisptr.get()).a()

    @property
    def sigma(self):
        return (<_hw.HullWhiteProcess*>self._thisptr.get()).sigma()


cdef class HullWhiteForwardProcess(ForwardMeasureProcess1D):
    def __init__(self,
                 HandleYieldTermStructure h,
                 Real a,
                 Real sigma):
        self._thisptr.reset(
            new _hw.HullWhiteForwardProcess(h.handle, a, sigma)
        )

    @property
    def a(self):
        return (<_hw.HullWhiteForwardProcess*>self._thisptr.get()).a()

    @property
    def sigma(self):
        return (<_hw.HullWhiteForwardProcess*>self._thisptr.get()).sigma()

```

## Detailed Analysis

### Classes Defined

- `HullWhiteProcess`
- `HullWhiteForwardProcess`

### Functions/Methods

- `__init__()`
- `__str__()`
- `a()`
- `sigma()`
- `__init__()`
- `a()`
- `sigma()`

## Keywords Extracted

7 keywords identified (see `hullwhite_process.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.cimport`
- `HandleYieldTermStructure`
- `Real`
- `quantlib.termstructures.yield_term_structure`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
