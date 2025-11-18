# Documentation: _oneassetoption.pxd

## File Metadata

- **Path:** `quantlib/instruments/_oneassetoption.pxd`
- **Size:** 932 bytes (28 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 2
- Lines of code: 28

## Source Code

```cython
from quantlib.types cimport Real
from .._option cimport Option
from quantlib.handle cimport shared_ptr
from .._exercise cimport Exercise
from .._payoffs cimport StrikedTypePayoff
from quantlib.pricingengines._pricing_engine cimport PricingEngine

cdef extern from 'ql/instruments/oneassetoption.hpp' namespace 'QuantLib' nogil:

    cdef cppclass OneAssetOption(Option):
        cppclass engine(PricingEngine):
            pass
        OneAssetOption(
            shared_ptr[StrikedTypePayoff]& payoff,
            shared_ptr[Exercise]& exercise
        )
        Real delta() except +
        Real deltaForward() except +
        Real elasticity() except +
        Real gamma() except +
        Real theta() except +
        Real thetaPerDay() except +
        Real vega() except +
        Real rho() except +
        Real dividendRho() except +
        Real strikeSensitivity() except +
        Real itmCashProbability() except +

```

## Detailed Analysis

### Classes Defined

- `OneAssetOption`
- `engine`

## Keywords Extracted

4 keywords identified (see `_oneassetoption.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.._exercise`
- `.._option`
- `.._payoffs`
- `Exercise`
- `Option`
- `PricingEngine`
- `Real`
- `StrikedTypePayoff`
- `quantlib.handle`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.types`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
