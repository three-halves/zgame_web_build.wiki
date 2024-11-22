import os

for f in os.walk(".", False):
    print(f)