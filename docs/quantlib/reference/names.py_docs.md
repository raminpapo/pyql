# Documentation: names.py

## File Metadata

- **Path:** `quantlib/reference/names.py`
- **Size:** 569 bytes (36 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

"""
This module defines string constants that are used as panda
    column names.
"""

**Code Statistics:**
- Classes: 0
- Functions/Methods: 0
- Lines of code: 36

## Source Code

```python
"""
This module defines string constants that are used as panda
    column names.
"""
# General

EXPIRY_DATE = 'dtExpiry'
TRADE_DATE = 'dtTrade'

SPOT = 'Spot'
PRICE_BID = 'PBid'
PRICE_ASK = 'PAsk'
PRICE = 'Price'

INTEREST_RATE = 'iRate'
DIVIDEND_YIELD = 'dRate'
MATURITY_DATE = 'dtMaturity'

# Options

OPTION_TYPE = 'Type'
EXERCISE_STYLE = 'Style'
STRIKE = 'Strike'
ATMVOL = 'ATMVol'
FORWARD = 'Fwd'
QUICKDELTA = 'QuickDelta'

IVOL_ASK = 'IVAsk'
IVOL_BID = 'IVBid'
IVOL_MID = 'IVMid'

CALL_OPTION = 'C'
PUT_OPTION = 'P'
EURO_EXERCISE = 'Euro'
AMER_EXERCISE = 'Amer'

```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

22 keywords identified (see `names.py_kw.md`)

## Related Files

*(No explicit imports/includes found)*

---
*Generated: 2025-11-18 08:04:21*
