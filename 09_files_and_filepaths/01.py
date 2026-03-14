from pathlib import Path


# Create a Path 
print(Path('spam', 'bacon', 'eggs'))

print(str(Path('spam', 'bacon', 'eggs')))

# Join paths
my_files = ['accounts.txt', 'shopping.csv', 'format.docx']

for filename in my_files:
    print(Path(r'C:\Users\edgar', filename))

