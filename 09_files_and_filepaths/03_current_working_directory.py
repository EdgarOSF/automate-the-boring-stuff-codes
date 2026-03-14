from pathlib import Path
import os


print(Path.cwd())

# Change the current working directory
os.chdir('C:\\Windows\\System32')
print(Path.cwd())
