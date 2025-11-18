# Documentation: _overnightindexfutureratehelper.pxd

## File Metadata

- **Path:** `quantlib/termstructures/yields/_overnightindexfutureratehelper.pxd`
- **Size:** 1,569 bytes (33 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 33

## Source Code

```cython
from quantlib.types cimport Real
from quantlib.cashflows.rateaveraging cimport RateAveraging
from ._rate_helpers cimport RateHelper
from quantlib.handle cimport Handle, shared_ptr
from quantlib.indexes._ibor_index cimport OvernightIndex
from quantlib.time._date cimport Date, Month, Year
from quantlib.time.frequency cimport Frequency
from quantlib._quote cimport Quote

cdef extern from 'ql/termstructures/yield/overnightindexfutureratehelper.hpp' namespace 'QuantLib':
    cdef cppclass OvernightIndexFutureRateHelper(RateHelper):
        OvernightIndexFutureRateHelper(
            Handle[Quote]& price,
            Date& value_date, # first day of reference period
            Date& maturity_date, # delivery Date
            shared_ptr[OvernightIndex] overnightIndex,
            Handle[Quote] convexityAdjustment, # = Handle[Quote](),
            RateAveraging averagingMethod)# = RateAveraging.Compound);

        Real convexityAdjustment()

    cdef cppclass SofrFutureRateHelper(OvernightIndexFutureRateHelper):
        SofrFutureRateHelper(Handle[Quote]& price,
                             Month referenceMonth,
                             Year referenceYear,
                             Frequency referenceFreq,
                             Handle[Quote]& convexityAdjustment) # = Handle<Quote>(),
        SofrFutureRateHelper(Real price,
                             Month referenceMonth,
                             Year referenceYear,
                             Frequency referenceFreq,
                             Real convexityAdjustment) # = 0,

```

## Detailed Analysis

### Classes Defined

- `OvernightIndexFutureRateHelper`
- `SofrFutureRateHelper`

## Keywords Extracted

4 keywords identified (see `_overnightindexfutureratehelper.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._rate_helpers`
- `Date`
- `Frequency`
- `Handle`
- `OvernightIndex`
- `Quote`
- `RateAveraging`
- `RateHelper`
- `Real`
- `quantlib._quote`
- `quantlib.cashflows.rateaveraging`
- `quantlib.handle`
- `quantlib.indexes._ibor_index`
- `quantlib.time._date`
- `quantlib.time.frequency`

---
*Generated: 2025-11-18 08:04:21*
