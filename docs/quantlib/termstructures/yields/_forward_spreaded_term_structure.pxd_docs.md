# Documentation: _forward_spreaded_term_structure.pxd

## File Metadata

- **Path:** `quantlib/termstructures/yields/_forward_spreaded_term_structure.pxd`
- **Size:** 536 bytes (16 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 16

## Source Code

```cython
from quantlib.handle cimport shared_ptr, Handle
from quantlib._quote cimport Quote
from ._flat_forward cimport YieldTermStructure
from quantlib.time._date cimport Date
from quantlib.time._daycounter cimport DayCounter


cdef extern from 'ql/termstructures/yield/forwardspreadedtermstructure.hpp' namespace 'QuantLib':

    cdef cppclass ForwardSpreadedTermStructure(YieldTermStructure):

        ForwardSpreadedTermStructure(
            Handle[YieldTermStructure]& yieldtermstruct,
            Handle[Quote]& spread
        ) except +

```

## Detailed Analysis

### Classes Defined

- `ForwardSpreadedTermStructure`

## Keywords Extracted

3 keywords identified (see `_forward_spreaded_term_structure.pxd_kw.md`)

## Related Files

**Imported modules:**

- `._flat_forward`
- `Date`
- `DayCounter`
- `Quote`
- `YieldTermStructure`
- `quantlib._quote`
- `quantlib.handle`
- `quantlib.time._date`
- `quantlib.time._daycounter`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
