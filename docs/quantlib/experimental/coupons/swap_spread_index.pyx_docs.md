# Documentation: swap_spread_index.pyx

## File Metadata

- **Path:** `quantlib/experimental/coupons/swap_spread_index.pyx`
- **Size:** 2,258 bytes (53 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

This is a cython source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 12
- Lines of code: 53

## Source Code

```cython
# cython: c_string_type=unicode, c_string_encoding=ascii

include '../../types.pxi'
cimport cython
from libcpp.string cimport string
from quantlib.indexes.swap_index cimport SwapIndex
cimport quantlib._index as _in
cimport quantlib.indexes._swap_index as _si
cimport quantlib.experimental.coupons._swap_spread_index as _ssi
from quantlib.handle cimport shared_ptr, static_pointer_cast, dynamic_pointer_cast

@cython.final
cdef class SwapSpreadIndex(InterestRateIndex):
    def __init__(self, string family_name, SwapIndex swap_index1,
                 SwapIndex swap_index2, Real gearing1=1.,
                 Real gearing2=-1.):
        self._thisptr = shared_ptr[_in.Index](
            new _ssi.SwapSpreadIndex(family_name,
                                     static_pointer_cast[_si.SwapIndex](swap_index1._thisptr),
                                     static_pointer_cast[_si.SwapIndex](swap_index2._thisptr),
                                     gearing1,
                                     gearing2))

    @property
    def gearing1(self):
        cdef shared_ptr[_ssi.SwapSpreadIndex] swap_spread_index = \
            dynamic_pointer_cast[_ssi.SwapSpreadIndex](self._thisptr)
        return swap_spread_index.get().gearing1()

    @property
    def gearing2(self):
        cdef shared_ptr[_ssi.SwapSpreadIndex] swap_spread_index = \
            dynamic_pointer_cast[_ssi.SwapSpreadIndex](self._thisptr)
        return swap_spread_index.get().gearing2()

    @property
    def swap_index1(self):
        cdef shared_ptr[_ssi.SwapSpreadIndex] swap_spread_index = \
            dynamic_pointer_cast[_ssi.SwapSpreadIndex](self._thisptr)
        cdef SwapIndex r = SwapIndex.__new__(SwapIndex)
        r._thisptr = static_pointer_cast[_in.Index](swap_spread_index.get().
                                                    swapIndex1())
        return r

    @property
    def swap_index2(self):
        cdef shared_ptr[_ssi.SwapSpreadIndex] swap_spread_index = \
            dynamic_pointer_cast[_ssi.SwapSpreadIndex](self._thisptr)
        cdef SwapIndex r = SwapIndex.__new__(SwapIndex)
        r._thisptr = static_pointer_cast[_in.Index](swap_spread_index.get().
                                                    swapIndex2())
        return r

```

## Detailed Analysis

### Classes Defined

- `SwapSpreadIndex`

### Functions/Methods

- `__init__()`
- `gearing1()`
- `gearing2()`
- `swap_index1()`
- `swap_index2()`

## Keywords Extracted

9 keywords identified (see `swap_spread_index.pyx_kw.md`)

## Related Files

**Imported modules:**

- `SwapIndex`
- `cython`
- `libcpp.string`
- `quantlib._index`
- `quantlib.experimental.coupons._swap_spread_index`
- `quantlib.handle`
- `quantlib.indexes._swap_index`
- `quantlib.indexes.swap_index`
- `shared_ptr`
- `string`

---
*Generated: 2025-11-18 08:04:21*
