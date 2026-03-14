from pathlib import Path


print(Path.cwd().is_absolute())

print(Path('spam/bacon/eggs').is_absolute())

# Get an absolute path from a relative path
r_path = Path('my/relative/path')
print(Path.cwd() / r_path)
