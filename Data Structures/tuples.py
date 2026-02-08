'''Tuples are like lists, but they can’t be changed once created. They’re immutable (unchangeable) sequences.
Use tuples for data that shouldn’t change:
Coordinates (x, y)
RGB colors (255, 0, 0)
Database records
Function return values
​'''


longitude = (34,45)
latitude = (67,34)

print(type(longitude))
print(type(latitude))


database_record = ('1023','4323')

print(database_record)
database_record[0]='334' #TypeError: 'tuple' object does not support item assignment
print(database_record) 

