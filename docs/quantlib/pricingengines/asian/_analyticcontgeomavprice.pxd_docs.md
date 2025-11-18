# Documentation: _analyticcontgeomavprice.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/asian/_analyticcontgeomavprice.pxd`
- **Size:** 510 bytes (13 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 13

## Source Code

```cython
from quantlib.handle cimport shared_ptr
from quantlib.processes._black_scholes_process cimport GeneralizedBlackScholesProcess
from quantlib.pricingengines._pricing_engine cimport PricingEngine


cdef extern from 'ql/pricingengines/asian/analytic_cont_geom_av_price.hpp' namespace 'QuantLib':

  cdef cppclass AnalyticContinuousGeometricAveragePriceAsianEngine(PricingEngine):
    AnalyticContinuousGeometricAveragePriceAsianEngine(
       shared_ptr[GeneralizedBlackScholesProcess] process
    ) except +
    

```

## Detailed Analysis

### Classes Defined

- `AnalyticContinuousGeometricAveragePriceAsianEngine`

## Keywords Extracted

3 keywords identified (see `_analyticcontgeomavprice.pxd_kw.md`)

## Related Files

**Imported modules:**

- `GeneralizedBlackScholesProcess`
- `PricingEngine`
- `quantlib.handle`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.processes._black_scholes_process`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
