lst1 = [1, 2, 3, 4, 5]
lst2 = [6, 7, 8, 9, 10, 11]
lst3 = []

for x, y in zip(lst1, lst2):
    lst3.extend([x, y])
print(lst3)

names = ['Finland', 'Sweden', 'Norway', 'Denmark', 'Iceland', 'Estonia', 'Russia']

# Use * to collect multiple values
# *nordic_countries, es, ru = names

# print(f"nordic_countries: {nordic_countries}")
# print(f"Estonia (es): {es}")
# print(f"Russia (ru): {ru}")

*nordic_countries, f, g = names

print(nordic_countries)