# Documentation: utilities.py

## File Metadata

- **Path:** `test/utilities.py`
- **Size:** 398 bytes (10 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

This is a python source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 1
- Lines of code: 10

## Source Code

```python
from quantlib.time.api import Actual365Fixed, NullCalendar
from quantlib.termstructures.yields.api import FlatForward

def flat_rate(rate, dc=Actual365Fixed(), reference_date=None):
     if reference_date is None:
          return FlatForward(
               settlement_days=0, calendar=NullCalendar(), forward=rate, daycounter=dc)
     else:
          return FlatForward(reference_date, rate, dc)

```

## Detailed Analysis


### Functions/Methods

- `flat_rate()`

## Keywords Extracted

1 keywords identified (see `utilities.py_kw.md`)

## Related Files

**Imported modules:**

- `Actual365Fixed`
- `FlatForward`
- `quantlib.termstructures.yields.api`
- `quantlib.time.api`

---
*Generated: 2025-11-18 08:04:21*
