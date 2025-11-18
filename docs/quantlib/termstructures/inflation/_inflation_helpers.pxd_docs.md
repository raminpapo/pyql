# Documentation: _inflation_helpers.pxd

## File Metadata

- **Path:** `quantlib/termstructures/inflation/_inflation_helpers.pxd`
- **Size:** 2,021 bytes (42 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 42

## Source Code

```cython
from quantlib._quote cimport Quote
from quantlib.handle cimport shared_ptr, Handle
from quantlib.time.businessdayconvention cimport BusinessDayConvention
from quantlib.time._date cimport Date
from quantlib.time._daycounter cimport DayCounter
from quantlib.time._calendar cimport Calendar
from quantlib.time._period cimport Period

from quantlib.indexes._inflation_index cimport (
    YoYInflationIndex, ZeroInflationIndex, CPI)
from quantlib.termstructures.inflation.inflation_traits cimport (
    ZeroInflationTraits, YoYInflationTraits)

cimport quantlib.termstructures._inflation_term_structure as _its
cimport quantlib.termstructures._yield_term_structure as _yts

cdef extern from 'ql/termstructures/inflation/inflationhelpers.hpp' namespace 'QuantLib' nogil:
    cdef cppclass ZeroCouponInflationSwapHelper(ZeroInflationTraits.helper):
        ZeroCouponInflationSwapHelper(
            const Handle[Quote]& quote,
            const Period& swap_obs_lag,  # lag on swap observation of index
            const Date& maturity,
            const Calendar& calendar,  #index may have null calendar as valid on every day
            BusinessDayConvention payment_convention,
            const DayCounter& day_counter,
            const shared_ptr[ZeroInflationIndex]& zii,
            CPI.InterpolationType observationInterpolation,
            const Handle[_yts.YieldTermStructure]& nominal_term_structure) except +

    # Year-on-year inflation-swap bootstrap helper
    cdef cppclass YearOnYearInflationSwapHelper(YoYInflationTraits.helper):
        YearOnYearInflationSwapHelper(
            const Handle[Quote]& quote,
            const Period& swap_obs_lag,
            const Date& maturity,
            const Calendar& calendar,
            BusinessDayConvention payment_convention,
            const DayCounter& day_counter,
            const shared_ptr[YoYInflationIndex]& yii,
            CPI.InterpolationType interpolation,
            const Handle[_yts.YieldTermStructure]& nominal_term_structure) except +

```

## Detailed Analysis

### Classes Defined

- `ZeroCouponInflationSwapHelper`
- `YearOnYearInflationSwapHelper`

## Keywords Extracted

5 keywords identified (see `_inflation_helpers.pxd_kw.md`)

## Related Files

**Imported modules:**

- `BusinessDayConvention`
- `Calendar`
- `Date`
- `DayCounter`
- `Period`
- `Quote`
- `quantlib._quote`
- `quantlib.handle`
- `quantlib.indexes._inflation_index`
- `quantlib.termstructures._inflation_term_structure`
- `quantlib.termstructures._yield_term_structure`
- `quantlib.termstructures.inflation.inflation_traits`
- `quantlib.time._calendar`
- `quantlib.time._date`
- `quantlib.time._daycounter`

---
*Generated: 2025-11-18 08:04:21*
