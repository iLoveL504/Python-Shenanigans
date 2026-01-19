# list comprehension

# Flatten the following list of lists of lists to a one dimensional list :
# list_of_lists =[[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# output
# [1, 2, 3, 4, 5, 6, 7, 8, 9]

list_of_lists =[[1, 2, 3], [4, 5, 6], [7, 8, 9]]

even_numbers = [x for column in list_of_lists for x in column]


print(list(set(even_numbers)))

# Using list comprehension create the following list of tuples:
# [(0, 1, 0, 0, 0, 0, 0),
# (1, 1, 1, 1, 1, 1, 1),
# (2, 1, 2, 4, 8, 16, 32),
# (3, 1, 3, 9, 27, 81, 243),
# (4, 1, 4, 16, 64, 256, 1024),
# (5, 1, 5, 25, 125, 625, 3125),
# (6, 1, 6, 36, 216, 1296, 7776),
# (7, 1, 7, 49, 343, 2401, 16807),
# (8, 1, 8, 64, 512, 4096, 32768),
# (9, 1, 9, 81, 729, 6561, 59049),
# (10, 1, 10, 100, 1000, 10000, 100000)]

myList = [(i, 1, i ** 1, i ** 2, i ** 3, i ** 4, i ** 5) for i in range(11)]
print(myList)

# Flatten out the following list:
# countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
# output:
# [['FINLAND','FIN', 'HELSINKI'], ['SWEDEN', 'SWE', 'STOCKHOLM'], ['NORWAY', 'NOR', 'OSLO']]

countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
countries_sorted = [[c[0].upper(), c[0][0:3].upper(), c[1].upper()] for row in countries for c in row]
print(countries_sorted)

# Change the following list to a list of dictionaries:
# output:
# [{'country': 'FINLAND', 'city': 'HELSINKI'},
# {'country': 'SWEDEN', 'city': 'STOCKHOLM'},
# {'country': 'NORWAY', 'city': 'OSLO'}]

countries_dict = [{'country': c[0].upper(), 'city': c[1].upper()} for row in countries for c in row]

print(countries_dict)

# Change the following list of lists to a list of concatenated strings
# names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
# output
# ['Asabeneh Yetaeyeh', 'David Smith', 'Donald Trump', 'Bill Gates']

names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
names_list = ['{} {}'.format(n[0], n[1]) for row in names for n in row]

print(names_list)