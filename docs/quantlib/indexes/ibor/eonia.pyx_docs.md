# Documentation: eonia.pyx

## File Metadata

- **Path:** `quantlib/indexes/ibor/eonia.pyx`
- **Size:** 315 bytes (9 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 9

## Source Code

```cython
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure
from . cimport _eonia as _eo
from ... cimport _index as _in

cdef class Eonia(OvernightIndex):

    def __init__(self, HandleYieldTermStructure yts=HandleYieldTermStructure()):
        self._thisptr.reset(new _eo.Eonia(yts.handle))

```

## Detailed Analysis

### Classes Defined

- `Eonia`

### Functions/Methods

- `__init__()`

## Keywords Extracted

3 keywords identified (see `eonia.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `...`
- `HandleYieldTermStructure`
- `_eonia`
- `_index`
- `quantlib.termstructures.yield_term_structure`

---
*Generated: 2025-11-18 08:04:21*
