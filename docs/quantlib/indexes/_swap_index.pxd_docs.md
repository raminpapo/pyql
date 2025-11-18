# Documentation: _swap_index.pxd

## File Metadata

- **Path:** `quantlib/indexes/_swap_index.pxd`
- **Size:** 3,053 bytes (65 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 65

## Source Code

```cython
"""
 Copyright (C) 2011, Enthought Inc
 Copyright (C) 2011, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

include '../types.pxi'
from libcpp cimport bool
from libcpp.string cimport string

from quantlib.currency._currency cimport Currency
from quantlib.handle cimport shared_ptr, Handle
from quantlib.indexes._interest_rate_index cimport InterestRateIndex
from quantlib.indexes._ibor_index cimport IborIndex, OvernightIndex
from quantlib.instruments._vanillaswap cimport VanillaSwap
from quantlib.instruments._overnightindexedswap cimport OvernightIndexedSwap
from quantlib.termstructures._yield_term_structure cimport YieldTermStructure
from quantlib.time._calendar cimport BusinessDayConvention
from quantlib.time._date cimport Date
from quantlib.time._period cimport Period
from quantlib.time._calendar cimport Calendar
from quantlib.time._daycounter cimport DayCounter
from quantlib.cashflows.rateaveraging cimport RateAveraging

cdef extern from 'ql/indexes/swapindex.hpp' namespace 'QuantLib' nogil:

    cdef cppclass SwapIndex(InterestRateIndex):
        SwapIndex(string& familyName,
                  Period& tenor,
                  Natural settlementDays,
                  Currency currency,
                  Calendar& calendar,
                  Period& fixedLegTenor,
                  BusinessDayConvention fixedLegConvention,
                  DayCounter& fixedLegDayCounter,
                  shared_ptr[IborIndex]& iborIndex)
        SwapIndex(const string& familyName,
                  const Period& tenor,
                  Natural settlementDays,
                  Currency currency,
                  const Calendar& fixingCalendar,
                  const Period& fixedLegTenor,
                  BusinessDayConvention fixedLegConvention,
                  const DayCounter& fixedLegDayCounter,
                  const shared_ptr[IborIndex]& iborIndex,
                  const Handle[YieldTermStructure]& discountingTermStructure)
        shared_ptr[VanillaSwap] underlyingSwap(const Date& fixingDate)
        shared_ptr[IborIndex] iborIndex()
        Handle[YieldTermStructure] forwardingTermStructure() except +
        Handle[YieldTermStructure] discountingTermStructure() except +

    cdef cppclass OvernightIndexedSwapIndex(SwapIndex):
        OvernightIndexedSwapIndex(string& familyName,
                                  Period& tenor,
                                  Natural settlementDays,
                                  Currency currency,
                                  shared_ptr[OvernightIndex]& overnightIndex,
                                  bool telescopic_value_dates, # = False
                                  RateAveraging averaging_method) # = RateAveraing.Compound
        shared_ptr[OvernightIndex] overnight_index()
        shared_ptr[OvernightIndexedSwap] underlying_swap(const Date& fixing_date)

```

## Detailed Analysis

### Classes Defined

- `SwapIndex`
- `OvernightIndexedSwapIndex`

## Keywords Extracted

12 keywords identified (see `_swap_index.pxd_kw.md`)

## Related Files

**Imported modules:**

- `BusinessDayConvention`
- `Calendar`
- `Currency`
- `Date`
- `DayCounter`
- `IborIndex`
- `InterestRateIndex`
- `OvernightIndexedSwap`
- `Period`
- `RateAveraging`
- `VanillaSwap`
- `YieldTermStructure`
- `bool`
- `libcpp`
- `libcpp.string`

---
*Generated: 2025-11-18 08:04:21*
