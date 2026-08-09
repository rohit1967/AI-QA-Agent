url = input("Enter URL: ")

print("\nLength:", len(url))
print("\nCharacters:")

for i, ch in enumerate(url):
    print(i, repr(ch))

print("\nFinal:")
print(repr(url))