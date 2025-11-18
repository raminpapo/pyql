# Documentation: twofactor_model.pyx

## File Metadata

- **Path:** `quantlib/models/shortrate/twofactor_model.pyx`
- **Size:** 1,117 bytes (32 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 9
- Lines of code: 32

## Source Code

```cython
from quantlib.types cimport Real, Time

from quantlib.handle cimport static_pointer_cast
from . cimport _twofactor_model as _tfm
cimport quantlib._stochastic_process as _sp
from quantlib.stochastic_process cimport StochasticProcess1D

cdef class ShortRateDynamics:

    @property
    def process_x(self):
        cdef StochasticProcess1D sp = StochasticProcess1D.__new__(StochasticProcess1D)
        sp._thisptr = static_pointer_cast[_sp.StochasticProcess](self._thisptr.get().xProcess())
        return sp

    @property
    def process_x(self):
        cdef StochasticProcess1D sp = StochasticProcess1D.__new__(StochasticProcess1D)
        sp._thisptr = static_pointer_cast[_sp.StochasticProcess](self._thisptr.get().yProcess())
        return sp

    def short_rate(self, Time t, Real x, Real y):
        return self._thisptr.get().shortRate(t, x, y)

cdef class TwoFactorModel(ShortRateModel):

    @property
    def dynamics(self):
        cdef ShortRateDynamics dyn = ShortRateDynamics.__new__(ShortRateDynamics)
        dyn._thisptr =  (<_tfm.TwoFactorModel*>self._thisptr.get()).dynamics()
        return dyn

```

## Detailed Analysis

### Classes Defined

- `ShortRateDynamics`
- `TwoFactorModel`

### Functions/Methods

- `process_x()`
- `process_x()`
- `short_rate()`
- `dynamics()`

## Keywords Extracted

7 keywords identified (see `twofactor_model.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Real`
- `StochasticProcess1D`
- `_twofactor_model`
- `quantlib._stochastic_process`
- `quantlib.handle`
- `quantlib.stochastic_process`
- `quantlib.types`
- `static_pointer_cast`

---
*Generated: 2025-11-18 08:04:21*
