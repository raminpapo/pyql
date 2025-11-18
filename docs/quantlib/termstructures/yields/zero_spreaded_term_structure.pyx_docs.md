# Documentation: zero_spreaded_term_structure.pyx

## File Metadata

- **Path:** `quantlib/termstructures/yields/zero_spreaded_term_structure.pyx`
- **Size:** 891 bytes (23 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 23

## Source Code

```cython
from cython.operator cimport dereference as deref
from quantlib.compounding cimport Compounding, Continuous
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure
from quantlib.time.daycounter cimport DayCounter
from quantlib.time.frequency cimport Frequency, NoFrequency
from quantlib.quote cimport Quote
from . cimport _zero_spreaded_term_structure as _zsts

cdef class ZeroSpreadedTermStructure(YieldTermStructure):
    def __init__(self, HandleYieldTermStructure h not None, Quote spread,
                 Compounding comp=Continuous, Frequency freq=NoFrequency,
                 DayCounter dc not None=DayCounter()):

        self._thisptr.reset(
            new _zsts.ZeroSpreadedTermStructure(
                h.handle,
                spread.handle(),
                comp,
                freq,
                deref(dc._thisptr)
            )
        )

```

## Detailed Analysis

### Classes Defined

- `ZeroSpreadedTermStructure`

### Functions/Methods

- `__init__()`

## Keywords Extracted

3 keywords identified (see `zero_spreaded_term_structure.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Compounding`
- `DayCounter`
- `Frequency`
- `HandleYieldTermStructure`
- `Quote`
- `_zero_spreaded_term_structure`
- `cython.operator`
- `dereference`
- `quantlib.compounding`
- `quantlib.quote`
- `quantlib.termstructures.yield_term_structure`
- `quantlib.time.daycounter`
- `quantlib.time.frequency`

---
*Generated: 2025-11-18 08:04:21*
