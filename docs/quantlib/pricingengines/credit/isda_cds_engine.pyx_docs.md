# Documentation: isda_cds_engine.pyx

## File Metadata

- **Path:** `quantlib/pricingengines/credit/isda_cds_engine.pyx`
- **Size:** 2,976 bytes (71 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 11
- Lines of code: 71

## Source Code

```cython
from cython.operator cimport dereference as deref
from libcpp cimport bool
from libcpp.vector cimport vector
from quantlib.handle cimport optional

from quantlib.pricingengines.engine cimport PricingEngine

cimport quantlib.pricingengines._pricing_engine as _pe
from . cimport _isda_cds_engine as _ice

cimport quantlib.termstructures._default_term_structure as _dts
cimport quantlib.termstructures._yield_term_structure as _yts
from quantlib.termstructures.default_term_structure cimport DefaultProbabilityTermStructure, HandleDefaultProbabilityTermStructure
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure, YieldTermStructure
from quantlib.termstructures.yields.rate_helpers cimport RateHelper
from quantlib.termstructures.credit.default_probability_helpers cimport CdsHelper

cpdef enum NumericalFix:
    No = _ice.No
    Taylor = _ice.Taylor

cpdef enum AccrualBias:
    HalfDayBias = _ice.HalfDayBias
    NoBias = _ice.NoBias

cpdef enum ForwardsInCouponPeriod:
    Flat = _ice.Flat
    Piecewise = _ice.Piecewise

cdef class IsdaCdsEngine(PricingEngine):

    def __init__(self, HandleDefaultProbabilityTermStructure ts not None,
                 double recovery_rate,
                 HandleYieldTermStructure discount_curve not None,
                 include_settlement_date_flows=None,
                 NumericalFix numerical_fix=NumericalFix.Taylor,
                 AccrualBias accrual_bias=AccrualBias.HalfDayBias,
                 ForwardsInCouponPeriod forwards_in_coupon_period=ForwardsInCouponPeriod.Piecewise):
        """
        constructor where client code is responsible for providing a default curve
        and an interest curve compliant with the ISDA specifications.
        """

        cdef optional[bool] settlement_flows
        if include_settlement_date_flows is not None:
            settlement_flows = <bool>include_settlement_date_flows

        self._thisptr.reset(
            new _ice.IsdaCdsEngine(ts.handle, recovery_rate,
                                   discount_curve.handle,
                                   settlement_flows,
                                   <_ice.NumericalFix>numerical_fix,
                                   <_ice.AccrualBias>accrual_bias,
                                   <_ice.ForwardsInCouponPeriod>forwards_in_coupon_period)
        )

    cdef inline _ice.IsdaCdsEngine* _get_cds_engine(self) nogil:
        return <_ice.IsdaCdsEngine*>(self._thisptr.get())

    @property
    def isda_rate_curve(self):
        cdef YieldTermStructure yts = YieldTermStructure.__new__(YieldTermStructure)
        yts._thisptr.reset(self._get_cds_engine().isdaRateCurve().currentLink().get())
        return yts

    @property
    def isda_credit_curve(self):
        cdef DefaultProbabilityTermStructure dts = DefaultProbabilityTermStructure.__new__(DefaultProbabilityTermStructure)
        dts._thisptr = self._get_cds_engine().isdaCreditCurve().currentLink()
        return dts

```

## Detailed Analysis

### Classes Defined

- `IsdaCdsEngine`

### Functions/Methods

- `__init__()`
- `isda_rate_curve()`
- `isda_credit_curve()`

## Keywords Extracted

11 keywords identified (see `isda_cds_engine.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `CdsHelper`
- `DefaultProbabilityTermStructure`
- `HandleYieldTermStructure`
- `PricingEngine`
- `RateHelper`
- `_isda_cds_engine`
- `bool`
- `cython.operator`
- `dereference`
- `libcpp`
- `libcpp.vector`
- `optional`
- `quantlib.handle`
- `quantlib.pricingengines._pricing_engine`

---
*Generated: 2025-11-18 08:04:21*
