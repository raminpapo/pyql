# Documentation: test_parse_ql_version_string.py

## File Metadata

- **Path:** `test/test_parse_ql_version_string.py`
- **Size:** 885 bytes (27 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

This is a python source file.

**Code Statistics:**
- Classes: 1
- Functions/Methods: 2
- Lines of code: 27

## Source Code

```python
import unittest

from quantlib.util.version import parse_ql_version_string


class TestParseQlVersionString(unittest.TestCase):

    def test_match_valid(self):

        version = parse_ql_version_string("1.2")
        self.assertEqual(version, (1, 2, None, None))
        version = parse_ql_version_string("1.2.3")
        self.assertEqual(version, (1, 2, 3, None))
        version = parse_ql_version_string("1.2.3-rc4")
        self.assertEqual(version, (1, 2, 3, 'rc4'))
        version = parse_ql_version_string("1.2-rc4")
        self.assertEqual(version, (1, 2, None, 'rc4'))

    def test_match_invalid(self):

        with self.assertRaises(ValueError):
            parse_ql_version_string("1")
        with self.assertRaises(ValueError):
            parse_ql_version_string("1-rc2")
        with self.assertRaises(ValueError):
            parse_ql_version_string("1.2.3.4.5")

```

## Detailed Analysis

### Classes Defined

- `TestParseQlVersionString`

### Functions/Methods

- `test_match_valid()`
- `test_match_invalid()`

## Keywords Extracted

3 keywords identified (see `test_parse_ql_version_string.py_kw.md`)

## Related Files

**Imported modules:**

- `parse_ql_version_string`
- `quantlib.util.version`
- `unittest`

---
*Generated: 2025-11-18 08:04:21*
