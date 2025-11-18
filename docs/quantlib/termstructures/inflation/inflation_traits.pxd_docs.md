# Documentation: inflation_traits.pxd

## File Metadata

- **Path:** `quantlib/termstructures/inflation/inflation_traits.pxd`
- **Size:** 488 bytes (11 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 5
- Lines of code: 11

## Source Code

```cython
from quantlib.termstructures._helpers cimport BootstrapHelper
from quantlib.termstructures._inflation_term_structure \
    cimport ZeroInflationTermStructure, YoYInflationTermStructure

cdef extern from 'ql/termstructures/inflation/inflationtraits.hpp' namespace 'QuantLib':
    cdef cppclass ZeroInflationTraits:
        ctypedef BootstrapHelper[ZeroInflationTermStructure] helper

    cdef cppclass YoYInflationTraits:
        ctypedef BootstrapHelper[YoYInflationTermStructure] helper

```

## Detailed Analysis

### Classes Defined

- `ZeroInflationTraits`
- `YoYInflationTraits`

## Keywords Extracted

5 keywords identified (see `inflation_traits.pxd_kw.md`)

## Related Files

**Imported modules:**

- `BootstrapHelper`
- `ZeroInflationTermStructure`
- `quantlib.termstructures._helpers`
- `quantlib.termstructures._inflation_term_structure`

---
*Generated: 2025-11-18 08:04:21*
