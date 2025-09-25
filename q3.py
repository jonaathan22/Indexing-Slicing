#Get the first 3 and last 3 characters.
#Input: "DataScience"
#Output: "Dat”  “nce"

Data = input("")
first = Data[0:3]
second = Data[-3::]
result = (first,second)
print(result)

# or 
"""Data = input("")
result = Data[0:3]+Data[-3:]   
print(result)"""