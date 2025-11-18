# Documentation: united_kingdom.pyx

## File Metadata

- **Path:** `quantlib/time/calendars/united_kingdom.pyx`
- **Size:** 1,750 bytes (49 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

    ''' United Kingdom calendars.

    Public holidays (data from http://www.dti.gov.uk/er/bankhol.htm):

        Saturdays
        Sundays
        New Year's Day, January 1st (possibly moved to Monday)
        Good Friday
        Easter Monday
        Early May Bank Holiday, first Monday of May
        Spring Bank Holiday, last Monday of May
        Summer Bank Holiday, last Monday of August
        Christmas Day, December 25th (possibly moved to Monday or Tuesday)
        Boxing Day, December 26th (possibly moved to Monday or Tuesday)

    Holidays for the stock exchange:

        Saturdays
        Sundays
        New Year's Day, January 1st (possibly moved to Monday)
        Good Friday
        Easter Monday
        Early May Bank Holiday, first Monday of May
        Spring Bank Holiday, last Monday of May
        Summer Bank Holiday, last Monday of August
        Christmas Day, December 25th (possibly moved to Monday or Tuesday)
        Boxing Day, December 26th (possibly moved to Monday or Tuesday)

    Holidays for the metals exchange:

        Saturdays
        Sundays
        New Year's Day, January 1st (possibly moved to Monday)
        Good Friday
        Easter Monday
        Early May Bank Holiday, first Monday of May
        Spring Bank Holiday, last Monday of May
        Summer Bank Holiday, last Monday of August
        Christmas Day, December 25th (possibly moved to Monday or Tuesday)
        Boxing Day, December 26th (possibly moved to Monday or Tuesday)
    '''

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 49

## Source Code

```cython
cimport quantlib.time.calendars._united_kingdom as _uk
from quantlib.time.calendar cimport Calendar

cdef class UnitedKingdom(Calendar):
    ''' United Kingdom calendars.

    Public holidays (data from http://www.dti.gov.uk/er/bankhol.htm):

        Saturdays
        Sundays
        New Year's Day, January 1st (possibly moved to Monday)
        Good Friday
        Easter Monday
        Early May Bank Holiday, first Monday of May
        Spring Bank Holiday, last Monday of May
        Summer Bank Holiday, last Monday of August
        Christmas Day, December 25th (possibly moved to Monday or Tuesday)
        Boxing Day, December 26th (possibly moved to Monday or Tuesday)

    Holidays for the stock exchange:

        Saturdays
        Sundays
        New Year's Day, January 1st (possibly moved to Monday)
        Good Friday
        Easter Monday
        Early May Bank Holiday, first Monday of May
        Spring Bank Holiday, last Monday of May
        Summer Bank Holiday, last Monday of August
        Christmas Day, December 25th (possibly moved to Monday or Tuesday)
        Boxing Day, December 26th (possibly moved to Monday or Tuesday)

    Holidays for the metals exchange:

        Saturdays
        Sundays
        New Year's Day, January 1st (possibly moved to Monday)
        Good Friday
        Easter Monday
        Early May Bank Holiday, first Monday of May
        Spring Bank Holiday, last Monday of May
        Summer Bank Holiday, last Monday of August
        Christmas Day, December 25th (possibly moved to Monday or Tuesday)
        Boxing Day, December 26th (possibly moved to Monday or Tuesday)
    '''

    def __cinit__(self, Market market=Market.Settlement):
        self._thisptr = _uk.UnitedKingdom(market)

```

## Detailed Analysis

### Classes Defined

- `UnitedKingdom`

### Functions/Methods

- `__cinit__()`

## Keywords Extracted

3 keywords identified (see `united_kingdom.pyx_kw.md`)

## Related Files

**Imported modules:**

- `Calendar`
- `http`
- `quantlib.time.calendar`
- `quantlib.time.calendars._united_kingdom`

---
*Generated: 2025-11-18 08:04:21*
