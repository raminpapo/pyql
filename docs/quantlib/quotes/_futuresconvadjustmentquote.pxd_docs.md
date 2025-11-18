# Documentation: _futuresconvadjustmentquote.pxd

## File Metadata

- **Path:** `quantlib/quotes/_futuresconvadjustmentquote.pxd`
- **Size:** 1,173 bytes (24 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 24

## Source Code

```cython
from libcpp.string cimport string
from quantlib.handle cimport Handle, shared_ptr
from quantlib.types cimport Real
from quantlib.time._date cimport Date
from quantlib.indexes._ibor_index cimport IborIndex
from .._quote cimport Quote

cdef extern from 'ql/quotes/futuresconvadjustmentquote.hpp' namespace 'QuantLib' nogil:
    cdef cppclass FuturesConvAdjustmentQuote(Quote):
            FuturesConvAdjustmentQuote(const shared_ptr[IborIndex]& index,
                                       const Date& futuresDate,
                                       Handle[Quote] futuresQuote,
                                       Handle[Quote] volatility,
                                       Handle[Quote] meanReversion)
            FuturesConvAdjustmentQuote(const shared_ptr[IborIndex]& index,
                                       const string& immCode,
                                       Handle[Quote] futuresQuote,
                                       Handle[Quote] volatility,
                                       Handle[Quote] meanReversion)
            Real futuresValue()
            Real volatility()
            Real meanReversion()
            Date immDate()

```

## Detailed Analysis

### Classes Defined

- `FuturesConvAdjustmentQuote`

## Keywords Extracted

3 keywords identified (see `_futuresconvadjustmentquote.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.._quote`
- `Date`
- `Handle`
- `IborIndex`
- `Quote`
- `Real`
- `libcpp.string`
- `quantlib.handle`
- `quantlib.indexes._ibor_index`
- `quantlib.time._date`
- `quantlib.types`
- `string`

---
*Generated: 2025-11-18 08:04:21*
