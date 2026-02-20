import os
p=os.getcwd()
print(p)
if not os.path.exists("tempdir1"):
    os.mkdir('tempdir1')
    os.chdir('C:/')
    print(os.getcwd())
    name = input("Enter your name:")
    print(name)
    os.mkdir('name')
    
 
