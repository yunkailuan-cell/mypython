import rewww
str="2abc2344552ab2abc2344552ab"

result=re.findall(r'(.ab)c\d+(\1)',str)
print(result[0][1])
