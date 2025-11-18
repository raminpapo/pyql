# Documentation: actual_actual.pyx

## File Metadata

- **Path:** `quantlib/time/daycounters/actual_actual.pyx`
- **Size:** 1,544 bytes (43 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

'''Actual/Actual day count

The day count can be calculated according to:

 - the ISDA convention, also known as "Actual/Actual (Historical)",
   "Actual/Actual", "Act/Act", and according to ISDA also "Actual/365",
   "Act/365", and "A/365";
 - the ISMA and US Treasury convention, also known as
   "Actual/Actual (Bond)";
 - the AFB convention, also known as "Actual/Actual (Euro)".

For more details, refer to
https://www.isda.org/a/pIJEE/The-Actual-Actual-Day-Count-Fraction-1999.pdf
'''

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 43

## Source Code

```cython
'''Actual/Actual day count

The day count can be calculated according to:

 - the ISDA convention, also known as "Actual/Actual (Historical)",
   "Actual/Actual", "Act/Act", and according to ISDA also "Actual/365",
   "Act/365", and "A/365";
 - the ISMA and US Treasury convention, also known as
   "Actual/Actual (Bond)";
 - the AFB convention, also known as "Actual/Actual (Euro)".

For more details, refer to
https://www.isda.org/a/pIJEE/The-Actual-Actual-Day-Count-Fraction-1999.pdf
'''

from . cimport _actual_actual as _aa
from quantlib.time.schedule cimport Schedule

cdef class ActualActual(DayCounter):
    ISMA = Convention.ISMA
    Bond = Convention.Bond
    ISDA = Convention.ISDA
    Historical = Convention.Historical
    AFB = Convention.AFB
    Euro = Convention.Euro

    def __init__(self, Convention convention=Convention.ISDA, Schedule schedule=Schedule.__new__(Schedule)):
        """ Actual/Actual day count

        The day count can be calculated according to:

        - the ISDA convention, also known as "Actual/Actual (Historical)",
          "Actual/Actual", "Act/Act", and according to ISDA also "Actual/365",
          "Act/365", and "A/365";
        - the ISMA and US Treasury convention, also known as
          "Actual/Actual (Bond)";
        - the AFB convention, also known as "Actual/Actual (Euro)".

        For more details, refer to
        https://www.isda.org/a/pIJEE/The-Actual-Actual-Day-Count-Fraction-1999.pdf
        """
        self._thisptr = new _aa.ActualActual(convention, schedule._thisptr)

```

## Detailed Analysis

### Classes Defined

- `ActualActual`

### Functions/Methods

- `__init__()`

## Keywords Extracted

6 keywords identified (see `actual_actual.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Schedule`
- `_actual_actual`
- `quantlib.time.schedule`

---
*Generated: 2025-11-18 08:04:21*
