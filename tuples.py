result = [1, 2, 3, 6, 7, 8, 9, 10, 11, 12, 13]
result = tuple(result)
print(result[:3] * 2 + result[3:4] * 9 + result[4:])

countries = ('Chad', 'Canada', 'USA', 'Germany', 'Netherlands')
print(countries[-1])

primes = (31, 37, 41, 43, 47, 53, 59, 61, 67, 71)
print(primes[:6])

countries = ('Romania', 'Poland', 'Estonia', 'Bulgaria', 'Slovakia', 'Slovenia', 'Hungary')
print(countries[2:])
print(countries[:-3])

countries = ('Australia', 'Russia', 'Nigeria', 'Chad', 'Canada', 'USA', 'Germany', 'Netherlands')
print(countries[3:-2])

countries = ('Romania', 'Poland', 'Estonia', 'Bulgaria', 'Slovakia', 'Slovenia', 'Hungary')
print(len(countries))

numbers = (12.5, 3.1415, 2.718, 9.8, 1.414, 1.1618, 1.324)
print(min(numbers) + max(numbers))

countries = ('Russia', 'Argentina', 'Spain', 'Slovakia', 'Canada', 'Slovenia', 'Italy')
print(countries.index('Slovenia'))

