# Documentation: test_payoff.py

## File Metadata

- **Path:** `test/test_payoff.py`
- **Size:** 570 bytes (18 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

This is a python source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 1
- Lines of code: 18

## Source Code

```python
import unittest

from quantlib.payoffs import PlainVanillaPayoff
from quantlib.option import OptionType

class PayoffTestCase(unittest.TestCase):

    def test_plain_vaniila_payoff(self):

        payoff = PlainVanillaPayoff(OptionType.Call, 10.0)

        self.assertEqual(payoff.option_type, OptionType.Call)
        self.assertEqual(payoff.strike, 10.0)
        self.assertEqual(payoff(30.), 20.)
        payoff = PlainVanillaPayoff(OptionType['Call'], 10.0)
        self.assertEqual(payoff.option_type, OptionType.Call)
        self.assertEqual(payoff.strike, 10.0)

```

## Detailed Analysis

### Classes Defined

- `PayoffTestCase`

### Functions/Methods

- `test_plain_vaniila_payoff()`

## Keywords Extracted

2 keywords identified (see `test_payoff.py_kw.md`)

## Related Files

**Imported modules:**

- `OptionType`
- `PlainVanillaPayoff`
- `quantlib.option`
- `quantlib.payoffs`
- `unittest`

---
*Generated: 2025-11-18 08:04:21*
