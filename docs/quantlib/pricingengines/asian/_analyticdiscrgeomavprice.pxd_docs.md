# Documentation: _analyticdiscrgeomavprice.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/asian/_analyticdiscrgeomavprice.pxd`
- **Size:** 507 bytes (13 lines)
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


cdef extern from 'ql/pricingengines/asian/analytic_discr_geom_av_price.hpp' namespace 'QuantLib':

  cdef cppclass AnalyticDiscreteGeometricAveragePriceAsianEngine(PricingEngine):
    AnalyticDiscreteGeometricAveragePriceAsianEngine(
       shared_ptr[GeneralizedBlackScholesProcess] process
    ) except +
    

```

## Detailed Analysis

### Classes Defined

- `AnalyticDiscreteGeometricAveragePriceAsianEngine`

## Keywords Extracted

3 keywords identified (see `_analyticdiscrgeomavprice.pxd_kw.md`)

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
