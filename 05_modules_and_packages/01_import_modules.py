# =====================================
# 1. Importing a module
# =====================================

import math

print(math.sqrt(25))
print(math.pow(2, 3))
print(math.pi)


# =====================================
# 2. Importing specific functions
# =====================================

from math import sqrt, factorial

print(sqrt(100))
print(factorial(5))


# =====================================
# 3. Importing with alias
# =====================================

import math as m

print(m.sqrt(64))
print(m.pi)


# =====================================
# 4. Importing multiple modules
# =====================================

import math
import random
import datetime

print(math.ceil(4.2))
print(random.randint(1, 100))
print(datetime.date.today())


# =====================================
# 5. Finding available module members
# =====================================

print(dir(math))


# =====================================
# 6. Checking module documentation
# =====================================

print(math.sqrt.__doc__)


# =====================================
# 7. Finding module location
# =====================================

print(math.__file__)
