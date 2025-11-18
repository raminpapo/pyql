# Documentation: util.py

## File Metadata

- **Path:** `quantlib/mlab/util.py`
- **Size:** 2,217 bytes (76 lines)
- **Language:** python
- **Extension:** `.py`

## Overview

"""
 Copyright (C) 2013, Enthought Inc
 Copyright (C) 2013, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

**Code Statistics:**
- Classes: 0
- Functions/Methods: 2
- Lines of code: 76

## Source Code

```python
"""
 Copyright (C) 2013, Enthought Inc
 Copyright (C) 2013, Patrick Henaff

 This program is distributed in the hope that it will be useful, but WITHOUT
 ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
 FOR A PARTICULAR PURPOSE.  See the license for more details.
"""

import numpy as np
from numbers import Number
from datetime import date


def common_shape(args):
    """
    Inspect the input arguments to a function and
    verify that the shapes are compatible, in a matlab sense:
    either scalar or arrays of identical shapes
    """

    # all non-scalar arguments must have the same shape, do not care if
    # it is a numpy type or not

    the_shape = None
    res = {}
    for a, value in args.items():

        if isinstance(value, Number) or \
           isinstance(value, str) or \
           isinstance(value, date):
            res[a] = ('scalar', None)
        else:
            if(the_shape is None):
                the_shape = np.shape(value)
                res[a] = ('array', the_shape)
            elif(the_shape == np.shape(value)):
                res[a] = ('array', the_shape)
            else:
                raise ValueError('Wrong shape for argument %s. \
                Excepting a scalar or array of shape %s' % \
                                 (a, str(the_shape)))

    return (the_shape, res)


def array_call(foo, shape, values):
    """
    Call function foo with all elements in array arguments
    return an output of same shape as array input elements
    """

    array_vars = [k for k, v in shape.items() if v[0] == 'array']
    scalar_vars = [k for k, v in shape.items() if v[0] == 'scalar']

    for key in array_vars:
        values[key] = np.ravel(values[key])

    nb_items = len(values[array_vars[0]])

    input_args = dict((key, 0) for key in shape)

    # fill scalar arguments once
    for key in scalar_vars:
        input_args[key] = values[key]

    # iterate through elements of array arguments
    # output is a list because foo may return a list.
    res = list()
    for i in range(nb_items):
        for key in array_vars:
            input_args[key] = values[key][i]
        res.append(foo(**input_args))

    return res

```

## Detailed Analysis


### Functions/Methods

- `common_shape()`
- `array_call()`

## Keywords Extracted

10 keywords identified (see `util.py_kw.md`)

## Related Files

**Imported modules:**

- `Number`
- `date`
- `datetime`
- `numbers`
- `numpy`

---
*Generated: 2025-11-18 08:04:21*
