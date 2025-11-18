# Documentation: option.pyx

## File Metadata

- **Path:** `quantlib/option.pyx`
- **Size:** 895 bytes (33 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

"""base option class

**Code Statistics:**
- Classes: 1
- Functions/Methods: 7
- Lines of code: 33

## Source Code

```cython
# Cython imports
from . cimport _option
from .exercise cimport Exercise
from .payoffs cimport Payoff

cdef class Option(Instrument):
    """base option class"""
    def __init__(self):
        raise NotImplementedError(
            'Cannot implement this abstract class. Use child like the '
            'VanillaOption'
        )

    Put = OptionType.Put
    Call = OptionType.Call

    def __str__(self):
        return '%s %s %s' % (
            type(self).__name__, str(self.exercise), str(self.payoff)
        )

    @property
    def exercise(self) -> Exercise:
        cdef Exercise ex = Exercise.__new__(Exercise)
        ex._thisptr = (<_option.Option*>self._thisptr.get()).exercise()
        return ex

    @property
    def payoff(self) -> Payoff:
        cdef Payoff po = Payoff.__new__(Payoff)
        po._thisptr = (<_option.Option*>self._thisptr.get()).payoff()
        return po

```

## Detailed Analysis

### Classes Defined

- `Option`

### Functions/Methods

- `__init__()`
- `__str__()`
- `exercise()`
- `payoff()`

## Keywords Extracted

8 keywords identified (see `option.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `.exercise`
- `.payoffs`
- `Exercise`
- `Payoff`
- `_option`

---
*Generated: 2025-11-18 08:04:21*
