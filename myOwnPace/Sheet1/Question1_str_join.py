### Q1 :- Print the given strings as per stated format.
'''
**Given strings**:

"Data" "Science" "Mentorship" "Program"
"By" "CampusX"

**Output**:

Data-Science-Mentorship-Program-started-By-CampusX


Concept- [Seperator and End]
'''

str = input('Enter some string : ').split()
str.insert(4,'started')
s = '-'.join(str)
print(s)