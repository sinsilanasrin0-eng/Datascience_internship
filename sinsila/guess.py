import random
num=int(input("guess a number between 1 and 20"))
grnerated_num =random.randint(1,20)
#print(generated_num)
c=True
while c:
    if(num==grnerated_num):
        print("you successfully predicted")
        break;
if(num<grnerated_num):
    print("you are predicted too low")
    
    if(num>grnerated_num):
        print("you are predicted too high")
        num=int(input("guess a number between 1 and 20"))
