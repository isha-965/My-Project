import os
p=os.getcwd()
print(p)
if not os.path.exists("tempdir"):
    os.mkdir('temp.dir')
    os.chdir('C:/')
    print(os.getcwd())