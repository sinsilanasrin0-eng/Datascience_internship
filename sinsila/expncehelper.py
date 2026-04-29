expences=[]
def expence_details():
    payee=input("Enter Name")
    amount=input("Enter amount")
    date=input("Enter date")
    expence=input("enter expence")
    expences.append((payee,amount,date,expence))
def display_():
    print(expences)
def delete_expence():
    i=int(input("Enter the index you want to remove"))
    expences.pop(i)
def update_expence():
    i=int(input("Enter the index you want to update"))
    payee=input("Enter Name")
    amount=input("Enter amount")
    date=input("Enter date")
    expence=input("enter expence")
    expences[i]=(payee,amount,date,expence)
def menu():
    print("Menu")
    print("1->For insert new expence")
    print("2->For Display expence")
    print("3->For Delete expence")
    print("4->For Update")
    op=int(input("Enter Your Option"))
    return op