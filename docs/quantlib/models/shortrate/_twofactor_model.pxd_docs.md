# Documentation: _twofactor_model.pxd

## File Metadata

- **Path:** `quantlib/models/shortrate/_twofactor_model.pxd`
- **Size:** 847 bytes (18 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 2
- Lines of code: 18

## Source Code

```cython
from quantlib.types cimport DiscountFactor, Rate, Real, Time
from quantlib.math._array cimport Array
from quantlib.models._model cimport ShortRateModel, AffineModel
from quantlib.handle cimport shared_ptr
from quantlib._stochastic_process cimport StochasticProcess1D

cdef extern from 'ql/models/shortrate/twofactormodel.hpp' namespace 'QuantLib' nogil:

    cdef cppclass TwoFactorModel(ShortRateModel):
        cppclass ShortRateDynamics:
            ShortRateDynamics(shared_ptr[StochasticProcess1D]& xProcess,
                              shared_ptr[StochasticProcess1D]& yProcess,
                              Real correlation)
            Rate shortRate(Time t, Real x, Real y)
            shared_ptr[StochasticProcess1D]& xProcess()
            shared_ptr[StochasticProcess1D]& yProcess()
        shared_ptr[ShortRateDynamics] dynamics()

```

## Detailed Analysis

### Classes Defined

- `TwoFactorModel`
- `ShortRateDynamics`

## Keywords Extracted

4 keywords identified (see `_twofactor_model.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Array`
- `DiscountFactor`
- `ShortRateModel`
- `StochasticProcess1D`
- `quantlib._stochastic_process`
- `quantlib.handle`
- `quantlib.math._array`
- `quantlib.models._model`
- `quantlib.types`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
