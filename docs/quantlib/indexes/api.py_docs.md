# Documentation: api.py

## File Metadata

- **Path:** `quantlib/indexes/api.py`
- **Size:** 847 bytes (23 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

"""
 Copyright (C) 2014, Enthought Inc
 Copyright (C) 2014, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

**Code Statistics:**
- Classes: 0
- Functions/Methods: 0
- Lines of code: 23

## Source Code

```python
"""
 Copyright (C) 2014, Enthought Inc
 Copyright (C) 2014, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

from .ibor.libor import Libor
from .ibor.euribor import Euribor, Euribor3M, Euribor6M
from .ibor.eonia import Eonia
from .ibor.sofr import Sofr
from .ibor.usdlibor import USDLibor
from .ibor_index import IborIndex
from .swap_index import SwapIndex
from .index_manager import IndexManager
from .swap.usd_libor_swap import UsdLiborSwapIsdaFixAm, UsdLiborSwapIsdaFixPm
from .swap.euribor_swap import EuriborSwapIsdaFixA, EuriborSwapIsdaFixB
from .region_registry import region_from_name
from .region import Region, CustomRegion
from .regions import *

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

8 keywords identified (see `api.py_kw.md`)

## Related Files

**Imported modules:**

- `.ibor.eonia`
- `.ibor.euribor`
- `.ibor.libor`
- `.ibor.sofr`
- `.ibor.usdlibor`
- `.ibor_index`
- `.index_manager`
- `.region`
- `.region_registry`
- `.regions`
- `.swap.euribor_swap`
- `.swap.usd_libor_swap`
- `.swap_index`
- `Eonia`
- `Euribor`

---
*Generated: 2025-11-18 08:04:21*
