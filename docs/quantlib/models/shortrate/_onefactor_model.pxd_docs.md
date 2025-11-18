# Documentation: _onefactor_model.pxd

## File Metadata

- **Path:** `quantlib/models/shortrate/_onefactor_model.pxd`
- **Size:** 847 bytes (19 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 3
- Lines of code: 19

## Source Code

```cython
from quantlib.types cimport DiscountFactor, Rate, Real, Time
from quantlib.math._array cimport Array
from quantlib.models._model cimport ShortRateModel, AffineModel
from quantlib.handle cimport shared_ptr
from quantlib._stochastic_process cimport StochasticProcess1D

cdef extern from 'ql/models/shortrate/onefactormodel.hpp' namespace 'QuantLib' nogil:

    cdef cppclass OneFactorModel(ShortRateModel):
        cppclass ShortRateDynamics:
            ShortRateDynamics(const shared_ptr[StochasticProcess1D]& process)
            Real variable(Time t, Rate r)
            Rate shortRate(Time t, Real variable)
            shared_ptr[StochasticProcess1D]& process()
        shared_ptr[ShortRateDynamics] dynamics()

    cdef cppclass OneFactorAffineModel(OneFactorModel, AffineModel):
        Real discountBond(Time now, Time maturity, Rate rate)

```

## Detailed Analysis

### Classes Defined

- `OneFactorModel`
- `ShortRateDynamics`
- `OneFactorAffineModel`

## Keywords Extracted

5 keywords identified (see `_onefactor_model.pxd_kw.md`)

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
