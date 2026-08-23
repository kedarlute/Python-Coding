firstname = ["Ajay", "piyali"]
lastname = ["sharma", "dixit"]
salary = [1000, 2000]
combined = list(map(lambda x, y, z: x + " " + y + " - " + str(z), firstname, lastname, salary))
print(combined)   # ['Ajay sharma', 'piyali dixit']

# filter =  order by desc/asc; group by; having; where; limit; offset
# map =  select; update; insert; delete with joins into multiple tables; subqueries; union; intersect; except
# reduce =  formula or aggregate functions like sum, avg, min, max, count; group by with having; order by desc/asc; limit; offset