# Documentation: _overnightindexfuture.pxd

## File Metadata

- **Path:** `quantlib/instruments/_overnightindexfuture.pxd`
- **Size:** 834 bytes (22 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 22

## Source Code

```cython
from libcpp cimport bool
from quantlib.types cimport Real
from quantlib.cashflows.rateaveraging cimport RateAveraging
from quantlib.handle cimport Handle, shared_ptr
from quantlib.indexes._ibor_index cimport OvernightIndex
from quantlib._instrument cimport Instrument
from quantlib._quote cimport Quote
from quantlib.time._date cimport Date

cdef extern from 'ql/instruments/overnightindexfuture.hpp' namespace 'QuantLib':
    cdef cppclass OvernightIndexFuture(Instrument):

        OvernightIndexFuture(
            shared_ptr[OvernightIndex] overnightIndex,
            const Date& valueDate,
            const Date& maturityDate,
            Handle[Quote] convexityAdjustment, # = Handle[Quote](),
            RateAveraging averagingMethod)# = RateAveraging.Compound);

        Real convexityAdjustment()
        bool isExpired()

```

## Detailed Analysis

### Classes Defined

- `OvernightIndexFuture`

## Keywords Extracted

3 keywords identified (see `_overnightindexfuture.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Date`
- `Handle`
- `Instrument`
- `OvernightIndex`
- `Quote`
- `RateAveraging`
- `Real`
- `bool`
- `libcpp`
- `quantlib._instrument`
- `quantlib._quote`
- `quantlib.cashflows.rateaveraging`
- `quantlib.handle`
- `quantlib.indexes._ibor_index`
- `quantlib.time._date`

---
*Generated: 2025-11-18 08:04:21*
