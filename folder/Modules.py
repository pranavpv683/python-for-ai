# Pattern 1: Import the whole module
import math
# Now use: math.sqrt(16)
math.sqrt(16)
# Pattern 2: Import specific items from a module
from math import sqrt, pi

sqrt(16)

# Import entire module
import random

# Use module functions
number = random.randint(1, 10)
choice = random.choice(["apple", "banana", "orange"])

# Date and time
import datetime
today = datetime.date.today()
print(today)  # 2024-01-15
# Now use: sqrt(16)

import os
current_dir = os.getcwd()
print(current_dir)

