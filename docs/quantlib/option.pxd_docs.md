# Documentation: option.pxd

## File Metadata

- **Path:** `quantlib/option.pxd`
- **Size:** 319 bytes (18 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

       """
       Attributes
       ----------
       Put
       Call
       """

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 18

## Source Code

```cython
from quantlib.instrument cimport Instrument

cdef extern from 'ql/option.hpp' namespace 'QuantLib::Option' nogil:
    cpdef enum class OptionType "QuantLib::Option::Type":
       """
       Attributes
       ----------
       Put
       Call
       """
       Put
       Call



cdef class Option(Instrument):
    pass

```

## Detailed Analysis

### Classes Defined

- `Option`

## Keywords Extracted

5 keywords identified (see `option.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Instrument`
- `quantlib.instrument`

---
*Generated: 2025-11-18 08:04:21*
