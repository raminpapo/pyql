# Documentation: instrument.pxd

## File Metadata

- **Path:** `quantlib/instrument.pxd`
- **Size:** 200 bytes (7 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 7

## Source Code

```cython
from quantlib.handle cimport shared_ptr
from quantlib.observable cimport Observable
from . cimport _instrument

cdef class Instrument(Observable):
    cdef shared_ptr[_instrument.Instrument] _thisptr

```

## Detailed Analysis

### Classes Defined

- `Instrument`

## Keywords Extracted

3 keywords identified (see `instrument.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Observable`
- `_instrument`
- `quantlib.handle`
- `quantlib.observable`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
