# Documentation: overnightindexfuture.pyx

## File Metadata

- **Path:** `quantlib/instruments/overnightindexfuture.pyx`
- **Size:** 1,130 bytes (27 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

    """ Future on a compounded overnight index investment.

    Compatible with SOFR futures and Sonia futures available on
    CME and ICE exchanges.
    """

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 27

## Source Code

```cython
from cython.operator cimport dereference as deref
from quantlib.handle cimport static_pointer_cast
from . cimport _overnightindexfuture as _oif
from quantlib.cashflows.rateaveraging cimport RateAveraging
from quantlib.indexes.ibor_index cimport OvernightIndex
cimport quantlib.indexes._ibor_index as _ii
from quantlib.quote cimport Quote
from quantlib.time.date cimport Date

cdef class OvernightIndexFuture(Instrument):
    """ Future on a compounded overnight index investment.

    Compatible with SOFR futures and Sonia futures available on
    CME and ICE exchanges.
    """
    def __init__(self, OvernightIndex overnight_index, Date value_date, Date maturity_date, Quote convexity_adjustment=Quote.__new__(Quote),
                 RateAveraging averaging_method=RateAveraging.Compound):
        self._thisptr.reset(
            new _oif.OvernightIndexFuture(
                static_pointer_cast[_ii.OvernightIndex](overnight_index._thisptr),
                value_date._thisptr,
                maturity_date._thisptr,
                convexity_adjustment.handle(),
                averaging_method
            )
        )

```

## Detailed Analysis

### Classes Defined

- `OvernightIndexFuture`

### Functions/Methods

- `__init__()`

## Keywords Extracted

6 keywords identified (see `overnightindexfuture.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Date`
- `OvernightIndex`
- `Quote`
- `RateAveraging`
- `_overnightindexfuture`
- `cython.operator`
- `dereference`
- `quantlib.cashflows.rateaveraging`
- `quantlib.handle`
- `quantlib.indexes._ibor_index`
- `quantlib.indexes.ibor_index`
- `quantlib.quote`
- `quantlib.time.date`
- `static_pointer_cast`

---
*Generated: 2025-11-18 08:04:21*
