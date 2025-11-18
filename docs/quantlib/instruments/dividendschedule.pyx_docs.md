# Documentation: dividendschedule.pyx

## File Metadata

- **Path:** `quantlib/instruments/dividendschedule.pyx`
- **Size:** 692 bytes (17 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 5
- Lines of code: 17

## Source Code

```cython
from quantlib.time.date cimport _qldate_from_pydate, _pydate_from_qldate
from quantlib.time._date cimport Date
from quantlib.types cimport Real
from quantlib.cashflows._dividend cimport DividendVector, Dividend

cdef class DividendSchedule:
    def __init__(self, list dividend_dates, vector[Real] dividends):
        cdef vector[Date] c_dividend_dates
        for d in dividend_dates:
            c_dividend_dates.push_back(_qldate_from_pydate(d))
        self.schedule = DividendVector(c_dividend_dates, dividends)

    def __iter__(self):
        cdef shared_ptr[Dividend] div
        for div in self.schedule:
            yield (_pydate_from_qldate(div.get().date()), div.get().amount())

```

## Detailed Analysis

### Classes Defined

- `DividendSchedule`

### Functions/Methods

- `__init__()`
- `__iter__()`

## Keywords Extracted

6 keywords identified (see `dividendschedule.pyx_kw.md`)

## Related Files

**Imported modules:**

- `Date`
- `DividendVector`
- `Real`
- `_qldate_from_pydate`
- `quantlib.cashflows._dividend`
- `quantlib.time._date`
- `quantlib.time.date`
- `quantlib.types`

---
*Generated: 2025-11-18 08:04:21*
