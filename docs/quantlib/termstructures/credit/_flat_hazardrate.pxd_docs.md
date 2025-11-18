# Documentation: _flat_hazardrate.pxd

## File Metadata

- **Path:** `quantlib/termstructures/credit/_flat_hazardrate.pxd`
- **Size:** 1,131 bytes (27 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 27

## Source Code

```cython
include '../../types.pxi'

from quantlib.termstructures._default_term_structure cimport DefaultProbabilityTermStructure
from quantlib.time._date cimport Date
from quantlib.time._daycounter cimport DayCounter
from quantlib.time._calendar cimport Calendar
from quantlib.handle cimport Handle
from quantlib._quote cimport Quote

cdef extern from 'ql/termstructures/credit/flathazardrate.hpp' namespace 'QuantLib':

    cdef cppclass FlatHazardRate(DefaultProbabilityTermStructure):
        FlatHazardRate(const Date& referenceDate,
                       const Handle[Quote]& hazardRate,
                       const DayCounter&)
        FlatHazardRate(const Date& referenceDate,
                       Rate hazardRate,
                       const DayCounter&)
        FlatHazardRate(Natural settlementDays,
                       const Calendar& calendar,
                       const Handle[Quote]& hazardRate,
                       const DayCounter&)
        FlatHazardRate(Natural settlementDays,
                       const Calendar& calendar,
                       Rate hazardRate,
                       const DayCounter&)

```

## Detailed Analysis

### Classes Defined

- `FlatHazardRate`

## Keywords Extracted

3 keywords identified (see `_flat_hazardrate.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `Date`
- `DayCounter`
- `DefaultProbabilityTermStructure`
- `Handle`
- `Quote`
- `quantlib._quote`
- `quantlib.handle`
- `quantlib.termstructures._default_term_structure`
- `quantlib.time._calendar`
- `quantlib.time._date`
- `quantlib.time._daycounter`

---
*Generated: 2025-11-18 08:04:21*
