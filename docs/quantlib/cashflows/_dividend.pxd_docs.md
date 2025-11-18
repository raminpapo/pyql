# Documentation: _dividend.pxd

## File Metadata

- **Path:** `quantlib/cashflows/_dividend.pxd`
- **Size:** 579 bytes (20 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 20

## Source Code

```cython
from libcpp.vector cimport vector
from quantlib.handle cimport shared_ptr
from quantlib.types cimport Real
from quantlib.time._date cimport Date

from .._cashflow cimport CashFlow

cdef extern from 'ql/cashflows/dividend.hpp' namespace 'QuantLib' nogil:
    cdef cppclass Dividend(CashFlow):
        pass

    cdef cppclass FixedDividend(Dividend):
        FixedDividend(
            Real amount,
            const Date& date)


    vector[shared_ptr[Dividend]] DividendVector(vector[Date]& dividendDates,
                                                vector[Real]& dividends)

```

## Detailed Analysis

### Classes Defined

- `Dividend`
- `FixedDividend`

## Keywords Extracted

4 keywords identified (see `_dividend.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.._cashflow`
- `CashFlow`
- `Date`
- `Real`
- `libcpp.vector`
- `quantlib.handle`
- `quantlib.time._date`
- `quantlib.types`
- `shared_ptr`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
