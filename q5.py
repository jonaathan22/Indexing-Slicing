#Reverse only "Data" while keeping "Science".
#Input: "DataScience"
#Output: "ataD” “Science"

Data = input("")
string = Data[-7::]
string2 = Data[::-1] #
string3 = string2[7::]
result = f'"{string3}","{string}"'
print(result)


# or
str[3::-1]+str[4:]