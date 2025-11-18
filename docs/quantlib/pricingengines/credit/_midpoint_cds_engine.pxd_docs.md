# Documentation: _midpoint_cds_engine.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/credit/_midpoint_cds_engine.pxd`
- **Size:** 717 bytes (18 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 18

## Source Code

```cython
include '../../types.pxi'
from libcpp cimport bool

from quantlib.handle cimport Handle, optional
from quantlib.termstructures._default_term_structure cimport DefaultProbabilityTermStructure
from quantlib.termstructures._yield_term_structure cimport YieldTermStructure
from quantlib.pricingengines._pricing_engine cimport PricingEngine

cdef extern from 'ql/pricingengines/credit/midpointcdsengine.hpp' namespace 'QuantLib':

    cdef cppclass MidPointCdsEngine(PricingEngine):
        MidPointCdsEngine(
              Handle[DefaultProbabilityTermStructure]&,
              Real recoveryRate,
              Handle[YieldTermStructure]& discountCurve,
              optional[bool] includeSettlementDateFlows
        )

```

## Detailed Analysis

### Classes Defined

- `MidPointCdsEngine`

## Keywords Extracted

3 keywords identified (see `_midpoint_cds_engine.pxd_kw.md`)

## Related Files

**Imported modules:**

- `DefaultProbabilityTermStructure`
- `Handle`
- `PricingEngine`
- `YieldTermStructure`
- `bool`
- `libcpp`
- `quantlib.handle`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.termstructures._default_term_structure`
- `quantlib.termstructures._yield_term_structure`

---
*Generated: 2025-11-18 08:04:21*
