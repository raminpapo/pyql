# Documentation: _usd_libor_swap.pxd

## File Metadata

- **Path:** `quantlib/indexes/swap/_usd_libor_swap.pxd`
- **Size:** 1,162 bytes (22 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 3
- Lines of code: 22

## Source Code

```cython
from quantlib.indexes._swap_index cimport SwapIndex
from quantlib.time._date cimport Period
from quantlib.handle cimport Handle
from quantlib.termstructures._yield_term_structure cimport YieldTermStructure

cdef extern from 'ql/indexes/swap/usdliborswap.hpp' namespace 'QuantLib' nogil:
    cdef cppclass UsdLiborSwapIsdaFixAm(SwapIndex):
        UsdLiborSwapIsdaFixAm(const Period& tenor,
                              const Handle[YieldTermStructure]& h)
                              #= Handle[YieldTermStructure]())
        UsdLiborSwapIsdaFixAm(const Period& tenor,
                              const Handle[YieldTermStructure]& forwarding,
                              const Handle[YieldTermStructure]& discounting)

    cdef cppclass UsdLiborSwapIsdaFixPm(SwapIndex):
        UsdLiborSwapIsdaFixPm(const Period& tenor,
                              const Handle[YieldTermStructure]& h)
                              #= Handle[YieldTermStructure]())
        UsdLiborSwapIsdaFixPm(const Period& tenor,
                              const Handle[YieldTermStructure]& forwarding,
                              const Handle[YieldTermStructure]& discounting)

```

## Detailed Analysis

### Classes Defined

- `UsdLiborSwapIsdaFixAm`
- `UsdLiborSwapIsdaFixPm`

## Keywords Extracted

4 keywords identified (see `_usd_libor_swap.pxd_kw.md`)

## Related Files

**Imported modules:**

- `Handle`
- `Period`
- `SwapIndex`
- `YieldTermStructure`
- `quantlib.handle`
- `quantlib.indexes._swap_index`
- `quantlib.termstructures._yield_term_structure`
- `quantlib.time._date`

---
*Generated: 2025-11-18 08:04:21*
