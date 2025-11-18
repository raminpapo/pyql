# Documentation: frequency.pxd

## File Metadata

- **Path:** `quantlib/time/frequency.pxd`
- **Size:** 1,214 bytes (54 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

        """Frequency of events

        Attributes
        ----------
        NoFrequency
            null frequency
        Once
            only once, e.g., a zero-coupon
        Annual
            once a year
        Semiannual
            twice a year
        EveryFourthMonth
            every fourth month
        Quarterly
            every third month
        Bimonthly
            every second month
        Monthly
            once a month
        EveryFourthWeek
            every fourth week
        Biweekly
            every second week
        Weekly
            once a week
        Daily
            once a day
        OtherFrequency
            some other unknown frequency
        """

**Code Statistics:**
- Classes: 1
- Functions/Methods: 4
- Lines of code: 54

## Source Code

```cython
from libcpp.string cimport string

cdef extern from 'ql/time/frequency.hpp' namespace "QuantLib" nogil:
    cpdef enum Frequency:
        """Frequency of events

        Attributes
        ----------
        NoFrequency
            null frequency
        Once
            only once, e.g., a zero-coupon
        Annual
            once a year
        Semiannual
            twice a year
        EveryFourthMonth
            every fourth month
        Quarterly
            every third month
        Bimonthly
            every second month
        Monthly
            once a month
        EveryFourthWeek
            every fourth week
        Biweekly
            every second week
        Weekly
            once a week
        Daily
            once a day
        OtherFrequency
            some other unknown frequency
        """
        NoFrequency
        Once
        Annual
        Semiannual
        EveryFourthMonth
        Quarterly
        Bimonthly
        Monthly
        EveryFourthWeek
        Biweekly
        Weekly
        Daily
        OtherFrequency

cdef extern from "<sstream>" namespace "std":
    cdef cppclass stringstream:
        stringstream& operator<<(Frequency)
        string str()

```

## Detailed Analysis

### Classes Defined

- `stringstream`

## Keywords Extracted

4 keywords identified (see `frequency.pxd_kw.md`)

## Related Files

**Imported modules:**

- `libcpp.string`
- `string`

---
*Generated: 2025-11-18 08:04:21*
