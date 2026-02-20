import os
p=os.getcwd()
print(p)
if not os.path.exists("tempdir1"):
    os.mkdir('tempdir1')
    
    
user = "Mac"
age = 25
amount = 100.123
print("ab", end="")
print("12", end="")


print(f"\nWelcome {user}, you are {age} years old, and your balance is ${amount:10.4f}")