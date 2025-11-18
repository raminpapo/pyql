# Documentation: _make_cds.pxd

## File Metadata

- **Path:** `quantlib/instruments/_make_cds.pxd`
- **Size:** 1,692 bytes (37 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

    """
    namespace QuantLib{
    static inline ext::shared_ptr<CreditDefaultSwap> cast(MakeCreditDefaultSwap& cds) { return (ext::shared_ptr<CreditDefaultSwap>)(cds);};
    }
    """

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 37

## Source Code

```cython
from quantlib.types cimport Real, Natural
from libcpp cimport bool
from quantlib.default cimport Protection
from quantlib.handle cimport shared_ptr, Handle
from quantlib.pricingengines._pricing_engine cimport PricingEngine
from quantlib.time._calendar cimport Calendar
from quantlib.time._daycounter cimport DayCounter
from quantlib.time._date cimport Date
from quantlib.time._period cimport Period
from quantlib.time.dategeneration cimport DateGeneration
from ._credit_default_swap cimport CreditDefaultSwap

cdef extern from 'ql/instruments/makecds.hpp' namespace 'QuantLib':
    """
    namespace QuantLib{
    static inline ext::shared_ptr<CreditDefaultSwap> cast(MakeCreditDefaultSwap& cds) { return (ext::shared_ptr<CreditDefaultSwap>)(cds);};
    }
    """
    cdef cppclass MakeCreditDefaultSwap:
        MakeCreditDefaultSwap(const Period& Tenor, Real couponRate)
        MakeCreditDefaultSwap(const Date& termDate, Real couponRate)

        CreditDefaultSwap operator() const
        shared_ptr[CreditDefaultSwap] operator() const

        MakeCreditDefaultSwap& withUpfrontRate(Real)
        MakeCreditDefaultSwap& withSide(Protection)
        MakeCreditDefaultSwap& withNominal(Real)
        MakeCreditDefaultSwap& withCouponTenor(Period)
        MakeCreditDefaultSwap& withDayCounter(DayCounter&)
        MakeCreditDefaultSwap& withLastPeriodDayCounter(DayCounter&)
        MakeCreditDefaultSwap& withDateGenerationRule(DateGeneration rule)
        MakeCreditDefaultSwap& withCashSettlementDays(Natural cashSettlementDays)

        MakeCreditDefaultSwap& withPricingEngine(const shared_ptr[PricingEngine]&)
    shared_ptr[CreditDefaultSwap] cast(MakeCreditDefaultSwap&) except +

```

## Detailed Analysis

### Classes Defined

- `MakeCreditDefaultSwap`

## Keywords Extracted

4 keywords identified (see `_make_cds.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._credit_default_swap`
- `Calendar`
- `CreditDefaultSwap`
- `Date`
- `DateGeneration`
- `DayCounter`
- `Period`
- `PricingEngine`
- `Protection`
- `Real`
- `bool`
- `libcpp`
- `quantlib.default`
- `quantlib.handle`
- `quantlib.pricingengines._pricing_engine`

---
*Generated: 2025-11-18 08:04:21*
