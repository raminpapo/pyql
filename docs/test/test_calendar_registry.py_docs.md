# Documentation: test_calendar_registry.py

## File Metadata

- **Path:** `test/test_calendar_registry.py`
- **Size:** 826 bytes (27 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

This is a python source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 3
- Lines of code: 27

## Source Code

```python
import unittest

from quantlib.time.calendar_registry import (
   initialize_code_registry, calendar_from_name
)
from quantlib.time.calendars.target import TARGET
from quantlib.time.calendars.united_states import UnitedStates

class CalendarRegistryTestCase(unittest.TestCase):

    def test_basic_usage(self):
        registry = initialize_code_registry()
        calendar = registry.from_name('TARGET')
        self.assertIsInstance(calendar, TARGET)

    def test_calendar_from_name_function(self):
        calendar = calendar_from_name('USA-GVT-BONDS')
        self.assertIsInstance(calendar, UnitedStates)
        self.assertIn('US government bond market', calendar.name)

    def test_help(self):
         registry = initialize_code_registry()

         content = registry.help()

         self.assertIsNotNone(content)

```

## Detailed Analysis

### Classes Defined

- `CalendarRegistryTestCase`

### Functions/Methods

- `test_basic_usage()`
- `test_calendar_from_name_function()`
- `test_help()`

## Keywords Extracted

8 keywords identified (see `test_calendar_registry.py_kw.md`)

## Related Files

**Imported modules:**

- `TARGET`
- `UnitedStates`
- `quantlib.time.calendar_registry`
- `quantlib.time.calendars.target`
- `quantlib.time.calendars.united_states`
- `unittest`

---
*Generated: 2025-11-18 08:04:21*
