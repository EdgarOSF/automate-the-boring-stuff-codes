from pathlib import Path


# Using the / operator
print(Path('spam') / 'bacon' / 'eggs')

print(Path('spam') / Path('bacon/eggs'))

print(Path('spam') / Path('bacon', 'eggs'))

# other example
home_folder = Path('C:/Users/esf')
sub_folder = Path('spam')
print(home_folder / sub_folder)
print(str(home_folder / sub_folder))
