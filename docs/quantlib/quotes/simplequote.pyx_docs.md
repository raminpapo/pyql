# Documentation: simplequote.pyx

## File Metadata

- **Path:** `quantlib/quotes/simplequote.pyx`
- **Size:** 993 bytes (32 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

""" Market element returning a stored value

**Code Statistics:**
- Classes: 1
- Functions/Methods: 7
- Lines of code: 32

## Source Code

```cython
from quantlib.types cimport Real
from quantlib.utilities.null cimport Null

from . cimport _simplequote as _sq

cdef class SimpleQuote(Quote):
    def __init__(self, Real value=Null[Real]()):
        """ Market element returning a stored value"""
        self._thisptr.reset(new _sq.SimpleQuote(value))

    def __str__(self):
        if self._thisptr and self._thisptr.get().isValid():
            return 'Simple Quote: %f' % self._thisptr.get().value()
        else:
            return 'Empty Quote'

    def __repr__(self):
        if self._thisptr and self._thisptr.get().isValid():
            return "SimpleQuote({0})".format(self._thisptr.get().value())
        else:
            return "SimpleQuote()"

    property value:
        def __get__(self):
            return self._thisptr.get().value()

        def __set__(self, double value):
            (<_sq.SimpleQuote*>self._thisptr.get()).setValue(value)

    def reset(self):
        (<_sq.SimpleQuote*>self._thisptr.get()).reset()

```

## Detailed Analysis

### Classes Defined

- `SimpleQuote`

### Functions/Methods

- `__init__()`
- `__str__()`
- `__repr__()`
- `__get__()`
- `__set__()`
- `reset()`

## Keywords Extracted

8 keywords identified (see `simplequote.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Null`
- `Real`
- `_simplequote`
- `quantlib.types`
- `quantlib.utilities.null`

---
*Generated: 2025-11-18 08:04:21*
