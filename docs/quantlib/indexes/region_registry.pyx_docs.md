# Documentation: region_registry.pyx

## File Metadata

- **Path:** `quantlib/indexes/region_registry.pyx`
- **Size:** 844 bytes (30 lines)
- **Language:** cython
- **Extension:** `.pyx`

## Overview

"""
 Copyright (C) 2016, Enthought Inc
 Copyright (C) 2016, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

**Code Statistics:**
- Classes: 0
- Functions/Methods: 1
- Lines of code: 30

## Source Code

```cython
"""
 Copyright (C) 2016, Enthought Inc
 Copyright (C) 2016, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

from quantlib.indexes.regions import (
    AustraliaRegion, EURegion, FranceRegion, UKRegion, USRegion)

from quantlib.util.object_registry import ObjectRegistry

REGISTERED_REGION = [
    AustraliaRegion, EURegion, FranceRegion, UKRegion, USRegion]

def initialize_region_registry():

    registry = ObjectRegistry('Region')

    for region_cls in REGISTERED_REGION:
        region = region_cls()
        registry.register(region.code, region)

    return registry

REGISTRY = initialize_region_registry()
region_from_name = REGISTRY.from_name

```

## Detailed Analysis


### Functions/Methods

- `initialize_region_registry()`

## Keywords Extracted

11 keywords identified (see `region_registry.pyx_kw.md`)

## Related Files

**Imported modules:**

- `ObjectRegistry`
- `quantlib.indexes.regions`
- `quantlib.util.object_registry`

---
*Generated: 2025-11-18 08:04:21*
