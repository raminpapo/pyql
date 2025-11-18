# Documentation: europeanoption.pyx

## File Metadata

- **Path:** `quantlib/instruments/europeanoption.pyx`
- **Size:** 682 bytes (19 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

European option on a single asset

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 19

## Source Code

```cython
""" European option on a single asset """
from . cimport _europeanoption as _eo
from ..payoffs cimport StrikedTypePayoff
from ..exercise cimport Exercise
from .. cimport _payoffs
from quantlib.handle cimport shared_ptr, static_pointer_cast

cdef class EuropeanOption(VanillaOption):
    """European option on a single asset"""
    def __init__(self, StrikedTypePayoff payoff not None, Exercise exercise not None):

        cdef shared_ptr[_payoffs.StrikedTypePayoff] payoff_ptr = \
            static_pointer_cast[_payoffs.StrikedTypePayoff](
                payoff._thisptr)

        self._thisptr.reset(
            new _eo.EuropeanOption(payoff_ptr, exercise._thisptr)
        )

```

## Detailed Analysis

### Classes Defined

- `EuropeanOption`

### Functions/Methods

- `__init__()`

## Keywords Extracted

4 keywords identified (see `europeanoption.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `..`
- `..exercise`
- `..payoffs`
- `Exercise`
- `StrikedTypePayoff`
- `_europeanoption`
- `_payoffs`
- `quantlib.handle`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
