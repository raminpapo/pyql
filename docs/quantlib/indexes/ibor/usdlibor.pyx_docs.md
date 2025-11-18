# Documentation: usdlibor.pyx

## File Metadata

- **Path:** `quantlib/indexes/ibor/usdlibor.pyx`
- **Size:** 569 bytes (17 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 17

## Source Code

```cython
from quantlib.handle cimport Handle, shared_ptr

from cython.operator cimport dereference as deref
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure
from . cimport _usdlibor as _usd
cimport quantlib._index as _in
from quantlib.time.date cimport Period


cdef class USDLibor(Libor):
    def __init__(self, Period tenor not None, HandleYieldTermStructure ts=HandleYieldTermStructure()):
        self._thisptr = shared_ptr[_in.Index](
            new _usd.USDLibor(
                deref(tenor._thisptr), ts.handle
            )
        )

```

## Detailed Analysis

### Classes Defined

- `USDLibor`

### Functions/Methods

- `__init__()`

## Keywords Extracted

3 keywords identified (see `usdlibor.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Handle`
- `HandleYieldTermStructure`
- `Period`
- `_usdlibor`
- `cython.operator`
- `dereference`
- `quantlib._index`
- `quantlib.handle`
- `quantlib.termstructures.yield_term_structure`
- `quantlib.time.date`

---
*Generated: 2025-11-18 08:04:21*
