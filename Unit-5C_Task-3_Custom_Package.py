import os
import sys

os.makedirs("mypackage", exist_ok=True)

open("mypackage/__init__.py", "w").close()

with open("mypackage/addition.py", "w") as f:
    f.write("def add(a, b):\n    return a + b\n")

with open("mypackage/subtraction.py", "w") as f:
    f.write("def subtract(a, b):\n    return a - b\n")

sys.path.insert(0, os.getcwd())

from mypackage.addition import add
from mypackage.subtraction import subtract

print("Addition:", add(20, 10))
print("Subtraction:", subtract(20, 10))