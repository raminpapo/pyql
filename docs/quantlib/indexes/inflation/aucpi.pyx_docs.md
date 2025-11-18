# Documentation: aucpi.pyx

## File Metadata

- **Path:** `quantlib/indexes/inflation/aucpi.pyx`
- **Size:** 470 bytes (12 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 12

## Source Code

```cython
from libcpp cimport bool
from . cimport _aucpi
from quantlib.time.frequency cimport Frequency
from quantlib.termstructures.inflation_term_structure cimport ZeroInflationTermStructure

cdef class AUCPI(ZeroInflationIndex):
    def __init__(self,
                 Frequency frequency,
                 bool revised,
                 ZeroInflationTermStructure ts=ZeroInflationTermStructure()):
        self._thisptr.reset(new _aucpi.AUCPI(frequency, revised, ts._handle))

```

## Detailed Analysis

### Classes Defined

- `AUCPI`

### Functions/Methods

- `__init__()`

## Keywords Extracted

3 keywords identified (see `aucpi.pyx_kw.md`)

## Related Files

**Imported modules:**

- `.`
- `Frequency`
- `ZeroInflationTermStructure`
- `_aucpi`
- `bool`
- `libcpp`
- `quantlib.termstructures.inflation_term_structure`
- `quantlib.time.frequency`

---
*Generated: 2025-11-18 08:04:21*
