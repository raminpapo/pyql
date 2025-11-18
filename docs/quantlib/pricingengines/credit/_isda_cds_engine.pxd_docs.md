# Documentation: _isda_cds_engine.pxd

## File Metadata

- **Path:** `quantlib/pricingengines/credit/_isda_cds_engine.pxd`
- **Size:** 1,516 bytes (41 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 6
- Lines of code: 41

## Source Code

```cython
include '../../types.pxi'
from libcpp cimport bool
from libcpp.vector cimport vector

from quantlib.handle cimport Handle, optional, shared_ptr
from quantlib.termstructures._default_term_structure cimport DefaultProbabilityTermStructure
from quantlib.termstructures._yield_term_structure cimport YieldTermStructure
from quantlib.pricingengines._pricing_engine cimport PricingEngine
from quantlib.termstructures.credit._credit_helpers cimport DefaultProbabilityHelper, CdsHelper
from quantlib.termstructures.yields._rate_helpers cimport RateHelper

cdef extern from 'ql/pricingengines/credit/isdacdsengine.hpp' namespace 'QuantLib':

    cdef cppclass IsdaCdsEngine(PricingEngine):
        IsdaCdsEngine(
            Handle[DefaultProbabilityTermStructure]&,
            Real recoveryRate,
            Handle[YieldTermStructure]& discountCurve,
            optional[bool] includeSettlementDateFlows, # = none
            NumericalFix, # = Taylor
            AccrualBias, # = NoBias
            ForwardsInCouponPeriod # = Piecewise
        )
        const Handle[YieldTermStructure]& isdaRateCurve()
        const Handle[DefaultProbabilityTermStructure]& isdaCreditCurve()
        void calculate()

cdef extern from 'ql/pricingengines/credit/isdacdsengine.hpp' namespace 'QuantLib::IsdaCdsEngine':

    cdef enum NumericalFix:
        No "QuantLib::IsdaCdsEngine::None"
        Taylor

    cdef enum AccrualBias:
        HalfDayBias
        NoBias

    cdef enum ForwardsInCouponPeriod:
        Flat
        Piecewise

```

## Detailed Analysis

### Classes Defined

- `IsdaCdsEngine`

## Keywords Extracted

4 keywords identified (see `_isda_cds_engine.pxd_kw.md`)

## Related Files

**Imported modules:**

- `DefaultProbabilityHelper`
- `DefaultProbabilityTermStructure`
- `Handle`
- `PricingEngine`
- `RateHelper`
- `YieldTermStructure`
- `bool`
- `libcpp`
- `libcpp.vector`
- `quantlib.handle`
- `quantlib.pricingengines._pricing_engine`
- `quantlib.termstructures._default_term_structure`
- `quantlib.termstructures._yield_term_structure`
- `quantlib.termstructures.credit._credit_helpers`
- `quantlib.termstructures.yields._rate_helpers`

---
*Generated: 2025-11-18 08:04:21*
