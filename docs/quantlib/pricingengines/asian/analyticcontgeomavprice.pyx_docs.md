# Documentation: analyticcontgeomavprice.pyx

## File Metadata

- **Path:** `quantlib/pricingengines/asian/analyticcontgeomavprice.pyx`
- **Size:** 1,033 bytes (24 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

    """ Pricing engine for European continuous geometric average price Asian

    This class implements a continuous geometric average price Asian option
    with European exercise.  The formula is from [1]_.

    References
    ----------
    .. [1] E.G. Haug "Option Pricing Formulas", pp. 96-97, 1997
    """

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 24

## Source Code

```cython
from quantlib.handle cimport static_pointer_cast, shared_ptr
cimport quantlib.pricingengines.asian._analyticcontgeomavprice as _acgap
from quantlib.processes.black_scholes_process cimport GeneralizedBlackScholesProcess
cimport quantlib.processes._black_scholes_process as _bsp


cdef class AnalyticContinuousGeometricAveragePriceAsianEngine(PricingEngine):
    """ Pricing engine for European continuous geometric average price Asian

    This class implements a continuous geometric average price Asian option
    with European exercise.  The formula is from [1]_.

    References
    ----------
    .. [1] E.G. Haug "Option Pricing Formulas", pp. 96-97, 1997
    """

    def __init__(self,  GeneralizedBlackScholesProcess process):
        cdef shared_ptr[_bsp.GeneralizedBlackScholesProcess] process_ptr = \
            static_pointer_cast[_bsp.GeneralizedBlackScholesProcess](process._thisptr)
        self._thisptr.reset(
            new _acgap.AnalyticContinuousGeometricAveragePriceAsianEngine(
                process_ptr))

```

## Detailed Analysis

### Classes Defined

- `AnalyticContinuousGeometricAveragePriceAsianEngine`

### Functions/Methods

- `__init__()`

## Keywords Extracted

5 keywords identified (see `analyticcontgeomavprice.pyx_kw.md`)

## Related Files

**Imported modules:**

- `GeneralizedBlackScholesProcess`
- `quantlib.handle`
- `quantlib.pricingengines.asian._analyticcontgeomavprice`
- `quantlib.processes._black_scholes_process`
- `quantlib.processes.black_scholes_process`
- `static_pointer_cast`

---
*Generated: 2025-11-18 08:04:21*
