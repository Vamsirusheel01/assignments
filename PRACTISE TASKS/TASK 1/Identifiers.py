#Use isidentifier() to test: student1, 1student, first_name, first-name. 


print('student1'.isidentifier()) 
print('1student'.isidentifier()) 
print('first_name'.isidentifier()) 
print('first-name'.isidentifier()) 

#Use keyword.iskeyword() to test: for, if, class, total. 
import keyword

print(keyword.iskeyword('for'))
print(keyword.iskeyword('if'))
print(keyword.iskeyword('class'))
print(keyword.iskeyword('total'))