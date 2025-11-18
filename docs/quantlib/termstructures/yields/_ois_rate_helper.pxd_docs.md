# Documentation: _ois_rate_helper.pxd

## File Metadata

- **Path:** `quantlib/termstructures/yields/_ois_rate_helper.pxd`
- **Size:** 4,209 bytes (82 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 4
- Lines of code: 82

## Source Code

```cython
from quantlib.types cimport Integer, Natural, Spread

from libcpp cimport bool

from quantlib._quote cimport Quote
from quantlib.cashflows.rateaveraging cimport RateAveraging
from quantlib.cashflows._coupon_pricer cimport FloatingRateCouponPricer
from quantlib.handle cimport shared_ptr, Handle, optional
from quantlib.time._date cimport Date
from quantlib.time._period cimport Period, Frequency
from quantlib.termstructures.helpers cimport Pillar
from quantlib.termstructures.yields._rate_helpers cimport RateHelper, RelativeDateRateHelper
from quantlib.indexes._ibor_index cimport OvernightIndex
from quantlib.time._calendar cimport Calendar
from quantlib.time.businessdayconvention cimport BusinessDayConvention

from .._yield_term_structure cimport YieldTermStructure

cdef extern from 'ql/termstructures/yield/oisratehelper.hpp' namespace 'QuantLib':
    cdef cppclass OISRateHelper(RelativeDateRateHelper):
        OISRateHelper(Natural settlementDays,
                      Period& tenor, # swap maturity
                      Handle[Quote]& fixedRate,
                      shared_ptr[OvernightIndex]& overnightIndex,
                      # exogenous discounting curve
                      Handle[YieldTermStructure]& discountingCurve, # = Handle<YieldTermStructure>()
                      bool telescopicValueDates, # False)
                      Integer paymentLag, # = 0
                      BusinessDayConvention paymentConvention, # = Following
                      Frequency paymentFrequency, #  = Annual
                      Calendar& paymentCalendar, # = Calendar()
                      Period& forwardStart, # = 0 * Days
                      Spread overnightSpread,
                      Pillar pillar, # = Pillar::LastRelevantDate,
                      Date customPillarDate, # = Date(),
                      RateAveraging averagingMethod,# = RateAveraging::Compound,
                      optional[bool] endOfMonth, # = boost::none
                      optional[Frequency] fixedPaymentFrequency, # = ext::nullopt,
                      Calendar fixedCalendar, # = Calendar(),
                      Natural lookbackDays, # = Null<Natural>(),
                      Natural lockoutDays, # = 0,
                      bool applyObservationShift,# = false,
                      #shared_ptr[FloatingRateCouponPricer] pricer
        ) except + # = 0.0
cdef extern from 'ql/termstructures/yield/oisratehelper.hpp' namespace 'QuantLib':
        OISRateHelper* OISRateHelper_ "new QuantLib::OISRateHelper" (
            Date startDate,
            Date endDate,
            Handle[Quote]& fixedRate,
            shared_ptr[OvernightIndex]& overnightIndex,
            # exogenous discounting curve
            Handle[YieldTermStructure]& discountingCurve, # = Handle<YieldTermStructure>()
            bool telescopicValueDates, # False)
            Integer paymentLag, # = 0
            BusinessDayConvention paymentConvention, # = Following
            Frequency paymentFrequency, #  = Annual
            Calendar& paymentCalendar, # = Calendar()
            Spread overnightSpread,
            Pillar pillar, # = Pillar::LastRelevantDate,
            Date customPillarDate, # = Date(),
            RateAveraging averagingMethod,# = RateAveraging::Compound,
            optional[bool] endOfMonth, # = boost::none
            optional[Frequency] fixedPaymentFrequency, # = ext::nullopt,
            Calendar fixedCalendar, # = Calendar(),
            Natural lookbackDays, # = Null<Natural>(),
            Natural lockoutDays, # = 0,
            bool applyObservationShift,# = false,
            #shared_ptr[FloatingRateCouponPricer] pricer
        ) except + # = 0.0

    # cdef cppclass DatedOISRateHelper(RateHelper):
    #     DatedOISRateHelper(
    #         Date& startDate,
    #         Date& endDate,
    #         Handle[Quote]& fixedRate,
    #         shared_ptr[OvernightIndex]& overnightIndex,
    #         # exogenous discounting curve
    #         Handle[YieldTermStructure] discountingCurve,# = Handle<YieldTermStructure>(),
    #         bool telescopicValueDates, #= false,
    #         RateAveraging averagingMethod #= RateAveraging::Compound)
    #     ) except +

```

## Detailed Analysis

### Classes Defined

- `OISRateHelper`
- `DatedOISRateHelper`

## Keywords Extracted

4 keywords identified (see `_ois_rate_helper.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.._yield_term_structure`
- `BusinessDayConvention`
- `Calendar`
- `Date`
- `FloatingRateCouponPricer`
- `Integer`
- `OvernightIndex`
- `Period`
- `Pillar`
- `Quote`
- `RateAveraging`
- `RateHelper`
- `YieldTermStructure`
- `bool`
- `libcpp`

---
*Generated: 2025-11-18 08:04:21*
