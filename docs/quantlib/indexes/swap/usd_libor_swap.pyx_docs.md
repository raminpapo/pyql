# Documentation: usd_libor_swap.pyx

## File Metadata

- **Path:** `quantlib/indexes/swap/usd_libor_swap.pyx`
- **Size:** 1,786 bytes (39 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 2
- Functions/Methods: 4
- Lines of code: 39

## Source Code

```cython
from cython.operator cimport dereference as deref
from quantlib.handle cimport shared_ptr
from quantlib.time.date cimport Period
from quantlib.termstructures.yield_term_structure cimport HandleYieldTermStructure
from quantlib.indexes.swap_index cimport SwapIndex

cimport quantlib.indexes.swap._usd_libor_swap as _ls
cimport quantlib._index as _in

cdef class UsdLiborSwapIsdaFixAm(SwapIndex):
    def __init__(self, Period tenor, HandleYieldTermStructure forwarding=HandleYieldTermStructure(),
                 HandleYieldTermStructure discounting=None):
        if discounting is None:
            self._thisptr = shared_ptr[_in.Index](
                new _ls.UsdLiborSwapIsdaFixAm(deref(tenor._thisptr),
                                              forwarding.handle)
            )
        else:
            self._thisptr = shared_ptr[_in.Index](
                new _ls.UsdLiborSwapIsdaFixAm(deref(tenor._thisptr),
                                              forwarding.handle,
                                              discounting.handle)
            )

cdef class UsdLiborSwapIsdaFixPm(SwapIndex):
    def __init__(self, Period tenor, HandleYieldTermStructure forwarding=HandleYieldTermStructure(),
                 HandleYieldTermStructure discounting=None):
        if discounting is None:
            self._thisptr = shared_ptr[_in.Index](
                new _ls.UsdLiborSwapIsdaFixPm(deref(tenor._thisptr),
                                              forwarding.handle)
            )
        else:
             self._thisptr = shared_ptr[_in.Index](
                new _ls.UsdLiborSwapIsdaFixPm(deref(tenor._thisptr),
                                              forwarding.handle,
                                              discounting.handle)
             )

```

## Detailed Analysis

### Classes Defined

- `UsdLiborSwapIsdaFixAm`
- `UsdLiborSwapIsdaFixPm`

### Functions/Methods

- `__init__()`
- `__init__()`

## Keywords Extracted

4 keywords identified (see `usd_libor_swap.pyx_kw.md`)

## Related Files

**Imported modules:**

- `HandleYieldTermStructure`
- `Period`
- `SwapIndex`
- `cython.operator`
- `dereference`
- `quantlib._index`
- `quantlib.handle`
- `quantlib.indexes.swap._usd_libor_swap`
- `quantlib.indexes.swap_index`
- `quantlib.termstructures.yield_term_structure`
- `quantlib.time.date`
- `shared_ptr`

---
*Generated: 2025-11-18 08:04:21*
