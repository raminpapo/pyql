# Documentation: _cashflow.pxd

## File Metadata

- **Path:** `quantlib/_cashflow.pxd`
- **Size:** 755 bytes (24 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 3
- Functions/Methods: 7
- Lines of code: 24

## Source Code

```cython
from quantlib.types cimport Real
from libcpp cimport bool
from libcpp.vector cimport vector

from quantlib.handle cimport shared_ptr, optional
from quantlib.time._date cimport Date

cdef extern from 'ql/event.hpp' namespace 'QuantLib' nogil:
    cdef cppclass Event:
        Date date()
        bool hasOccurred(Date& refDate,
                         optional[bool] includeRefDate)

cdef extern from 'ql/cashflow.hpp' namespace 'QuantLib' nogil:
    cdef cppclass CashFlow(Event):
        Real amount() except +

    ctypedef vector[shared_ptr[CashFlow]] Leg

cdef extern from 'ql/cashflows/simplecashflow.hpp' namespace 'QuantLib' nogil:
    cdef cppclass SimpleCashFlow(CashFlow):
        SimpleCashFlow(Real amount,
                       Date& date)

```

## Detailed Analysis

### Classes Defined

- `Event`
- `CashFlow`
- `SimpleCashFlow`

## Keywords Extracted

6 keywords identified (see `_cashflow.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Date`
- `Real`
- `bool`
- `libcpp`
- `libcpp.vector`
- `quantlib.handle`
- `quantlib.time._date`
- `quantlib.types`
- `shared_ptr`
- `vector`

---
*Generated: 2025-11-18 08:04:21*
