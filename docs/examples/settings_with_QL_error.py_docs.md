# Documentation: settings_with_QL_error.py

## File Metadata

- **Path:** `examples/settings_with_QL_error.py`
- **Size:** 1,015 bytes (38 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

This is a python source file.

**Code Statistics:**
- Classes: 0
- Functions/Methods: 0
- Lines of code: 38

## Source Code

```python
from __future__ import print_function
# This code throws a QuantLib::Error that terminates python
# Settings is set by default to today's date.
# If dt_payment is in the past, a QuantLib::Error is thrown from c++
import logging


from quantlib.quotes import SimpleQuote
from quantlib.termstructures.yields.api import FlatForward
from quantlib.time.api import Actual360, Date, NullCalendar, TARGET


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

calendar = TARGET()

date_today      = Date(6,9,2011)
date_payment    = Date(6,12,2000)
settlement_days = 2

quote = SimpleQuote(value=0.03)

term_structure = FlatForward(
    settlement_days = settlement_days,
    quote           = quote,
    calendar        = NullCalendar(),
    daycounter      = Actual360()
)

try:
    df_1 = term_structure.discount(date_payment)
    print('rate: %f df_1: %f' % (quote.value, df_1))
except RuntimeError as exc:
    logger.error('Evaluation date and discount date issue.')
    logger.exception(exc)


```

## Detailed Analysis

See source code above for implementation details.

## Keywords Extracted

2 keywords identified (see `settings_with_QL_error.py_kw.md`)

## Related Files

**Imported modules:**

- `Actual360`
- `FlatForward`
- `SimpleQuote`
- `__future__`
- `c`
- `logging`
- `print_function`
- `quantlib.quotes`
- `quantlib.termstructures.yields.api`
- `quantlib.time.api`

---
*Generated: 2025-11-18 08:04:21*
