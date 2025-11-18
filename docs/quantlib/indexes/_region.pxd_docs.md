# Documentation: _region.pxd

## File Metadata

- **Path:** `quantlib/indexes/_region.pxd`
- **Size:** 1,025 bytes (42 lines)
- **Language:** cython
- **Extension:** `.pxd`

## Overview

"""
 Copyright (C) 2016, Enthought Inc
 Copyright (C) 2016, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

**Code Statistics:**
- Classes: 7
- Functions/Methods: 8
- Lines of code: 42

## Source Code

```cython
"""
 Copyright (C) 2016, Enthought Inc
 Copyright (C) 2016, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

include '../types.pxi'
from libcpp cimport bool
from libcpp.string cimport string


cdef extern from 'ql/indexes/region.hpp' namespace 'QuantLib':

    cdef cppclass Region nogil:
        Region()
        Region(Region&)
        string name()
        string code()
        
    cdef cppclass CustomRegion(Region):
        CustomRegion()
        CustomRegion(string& name,
                     string& code) except +

    cdef cppclass AustraliaRegion(Region):
        AustraliaRegion()

    cdef cppclass EURegion(Region):
        EuRegion()

    cdef cppclass FranceRegion(Region):
        FranceRegion()
        
    cdef cppclass UKRegion(Region):
        UKRegion()

    cdef cppclass USRegion(Region):
        USRegion()

```

## Detailed Analysis

### Classes Defined

- `CustomRegion`
- `AustraliaRegion`
- `EURegion`
- `FranceRegion`
- `UKRegion`
- `USRegion`

## Keywords Extracted

17 keywords identified (see `_region.pxd_kw.md`)

## Related Files

**Imported modules:**

- `bool`
- `libcpp`
- `libcpp.string`
- `string`

---
*Generated: 2025-11-18 08:04:21*
