import json
import random
import string
from pathlib import Path   # To know the path for jsonFile



class Bank:
    database = 'data.json'
    data = []

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("no such file exist ")
    except Exception as err:
        print(f"an exception occured as {err}")

    @classmethod
    def __update(cls):
        with open(cls.database,'w') as fs:
            fs.write(json.dumps(Bank.data))

    @classmethod
    def __generateAccountNo(cls):
        alpha = random.choices(string.ascii_letters,k = 3)
        num = random.choices(string.digits,k = 3)
        spchar = random.choices("!@#$%^&*()_+",k = 1)
        id = alpha + num + spchar
        random.shuffle(id)
        return "".join(id)
    



    def Createaccount(self):
        info = {
            "name" : input("Tell your name: "),
            "age" : int(input("Tell your age: ")),
            "email" : input("Tell your email: "),
            "pin" : int(input("Tell your pin: ")),
            "accountNO." : Bank.__generateAccountNo(),
            "balance" : 0
        }

        if info['age'] < 18 or len(str(info['pin'])) !=4 :
            print("Sorry , You cannot create your account")
        else:
            print("Account has been created Successfully")
            for i in info:
                print(f"{i} :{info[i]}")
            print("Please note your Account number")

            Bank.data.append(info)

            Bank.__update()


    def Deposit(self):
        accountNo = input("Tell your account number: ")
        pin = int(input("Tell your pin: "))

        userdata = [i for i in Bank.data if i['accountNO.'] == accountNo and i['pin'] == pin]

        if userdata == False:
            print("Sorry no data found")
        else:
            amount = int(input("how much money you want to deposit: "))
            if amount > 10000:
                print("Sorry you cannot deposit more than 10000 at a time")
            else:
                userdata[0]['balance'] += amount
                Bank.__update()
                print("Amount has been deposited successfully")


    def Withdraw(self):
            accountNo = input("Tell your account number: ")
            pin = int(input("Tell your pin: "))
    
            userdata = [i for i in Bank.data if i['accountNO.'] == accountNo and i['pin'] == pin]
    
            if userdata == False:
                print("Sorry no data found")
            else:
                amount = int(input("how much money you want to withdraw: "))
                if userdata[0]['balance'] < amount:
                    print("Sorry you don't have enough balance")
                else:
                    userdata[0]['balance'] -= amount
                    Bank.__update()
                    print("Amount has been withdrawn successfully")


    def Showdetails(self):
        accountNo = input("Tell your account number: ")
        pin = int(input("Tell your pin: "))

        userdata = [i for i in Bank.data if i['accountNO.'] == accountNo and i['pin'] == pin]
        print("your details are as follows: ")
        for i in userdata[0]:
            print(f"{i}: {userdata[0][i]}")


    def Updatedetails(self):
        accountNo = input("Tell your account number: ")
        pin = int(input("Tell your pin: "))

        userdata = [i for i in Bank.data if i['accountNO.'] == accountNo and i['pin'] == pin]

        if userdata == False:
            print("Sorry no data found")
        else:
            print("You can update your name, age, pin and email")
            print("Fill the details you want to update and leave the rest blank")

            newdata = {
                "name" : input("Tell new name or press enter: "),
                "age" : input("Tell new age or press enter: "),
                "email" : input("Tell new email or press enter: "),
                "pin" : int(input("Tell new pin or press enter: "))

            }

            if newdata['name'] == "":
                newdata['name'] = userdata[0]['name']
            if newdata['age'] == "":
                newdata['age'] = userdata[0]['age']
            if newdata['email'] == "":
                newdata['email'] = userdata[0]['email']
            if newdata['pin'] == "":
                newdata['pin'] = userdata[0]['pin']

            newdata['name'] = str(newdata['name'])
            newdata['age'] = int(newdata['age'])
            newdata['pin'] = int(newdata['pin'])
            newdata['email'] = str(newdata['email'])


            newdata['accountNO.'] = userdata[0]['accountNO.']
            newdata['balance'] = userdata[0]['balance']

            if type(newdata['age']) != int or type(newdata['pin']) != int or len(str(newdata['pin'])) != 4:
                print("Sorry you cannot update your details")

            for i in newdata:
                if newdata[i] == userdata[0][i]:
                    continue
                else:
                    userdata[0][i] = newdata[i]
            Bank.__update()
            print("Your details have been updated successfully")


    def Deleteaccount(self):
        accountNo = input("Tell your account number: ")
        pin = int(input("Tell your pin: "))

        userdata = [i for i in Bank.data if i['accountNO.'] == accountNo and i['pin'] == pin]

        if userdata == False:
            print("Sorry no data found")
        else:
            check = input("Are you sure you want to delete your account? (yes/no): ")
            if check.lower() == "yes":
                Bank.data.remove(userdata[0])
                Bank.__update()
                print("Your account has been deleted successfully")
            else:
                print("Bypassed, your account has not been deleted")
            
            
user = Bank()
print("press 1 for creating an account")
print("press 2 for Depositting the money in the bank")
print("press 3 for withdrawing the money")
print("press 4 for details")
print("press 5 for updating the details")
print("press 6 for deleting your account")

check = int(input("Tell your response: "))

if check == 1:
    user.Createaccount()
if check == 2:
    user.Deposit()
if check == 3:
    user.Withdraw()
if check == 4:
    user.Showdetails()
if check == 5:
    user.Updatedetails()
if check == 6:
    user.Deleteaccount()
