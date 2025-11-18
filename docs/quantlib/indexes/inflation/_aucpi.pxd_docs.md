# Documentation: _aucpi.pxd

## File Metadata

- **Path:** `quantlib/indexes/inflation/_aucpi.pxd`
- **Size:** 707 bytes (18 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 18

## Source Code

```cython
from libcpp cimport bool
from .._inflation_index cimport ZeroInflationIndex, YoYInflationIndex
from quantlib.handle cimport Handle
from quantlib.termstructures._inflation_term_structure cimport ZeroInflationTermStructure, YoYInflationTermStructure
from quantlib.time.frequency cimport Frequency


cdef extern from 'ql/indexes/inflation/aucpi.hpp' namespace 'QuantLib' nogil:
    cdef cppclass AUCPI(ZeroInflationIndex):
        AUCPI(Frequency frequency,
              bool revised,
              const Handle[ZeroInflationTermStructure]& ts)

        YYAUCPI(Frequency frequency,
                bool revised,
                bool interpolated,
                const Handle[YoYInflationTermStructure]& ts)

```

## Detailed Analysis

### Classes Defined

- `AUCPI`

## Keywords Extracted

4 keywords identified (see `_aucpi.pxd_kw.md`)

## Related Files

**Imported modules:**

- `.._inflation_index`
- `Frequency`
- `Handle`
- `ZeroInflationIndex`
- `ZeroInflationTermStructure`
- `bool`
- `libcpp`
- `quantlib.handle`
- `quantlib.termstructures._inflation_term_structure`
- `quantlib.time.frequency`

---
*Generated: 2025-11-18 08:04:21*
