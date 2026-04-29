from expncehelper import *
y=0
while y==0:
    opt=menu()
    if(opt==1):
       expence_details()
    if(opt==2):
       display_() 
    if(opt==3):
       delete_expence()
    if(opt==4):
       update_expence()
    y=int(input("Do you want to continue?Press 0 for yes"))