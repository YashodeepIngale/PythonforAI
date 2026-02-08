

'''

Sets are collections that only store unique values. They automatically remove duplicates.
Think of sets like:
A bag of unique marbles
Guest list (each person once)
Unique tags or categories
You can create sets two ways: with set() or with curly braces {} (but only when it has values).
'''

alpha =  {'A','A','E','I','I','O','U','U'}
print(alpha)

alpha.add('Z')
print(alpha)

list1 = ['Apple','Apple','Mango'] #List
list2 = set(list1) # Converting list to set 
print(list2) # set