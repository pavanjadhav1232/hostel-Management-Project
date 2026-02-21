import json
import random
import string
from pathlib import Path

class Hostel:
    database = 'data.json'
    data = []
    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.load(fs)
        else:
            print("No such file exists")
    except Exception as err:
        print(f"An error occured as {err}")
    @classmethod
    def __update(cls):
        with open(cls.database, 'w') as fs:
            json.dump(Hostel.data, fs, indent=4)

    @classmethod
    def __hidgenerate(cls):
        alpha = random.choices(string.ascii_letters,k=3)
        digits = random.choices(string.digits, k = 3)
        id = alpha + digits
        return "".join(id)
    
    def createaccount(self):
        stuinfo ={
            "Name" : input("Enter student Name:"),
            "age" : int(input("Enter student's current or running age:")),
            "mobileno" : int(input("Enter contact numbeer of student:")),
            "e-mail" : input("Enter student's e-mail address :"),
            "std" : input("Enter student's current studying class: "),
            "Address" : input("Enter your permanent adress :"),
            "Hostel_id" : Hostel.__hidgenerate(),
            "Hostel_Name": "Cityscape Hostel",
            "PIN" : int(input("Set 4 digit PIN for access your account :")),
            "Fees_paid" : 0            
            }
        prntinfo = {
            "parentName" : input("Enter your Parent name:"),
            "PrntMOBILE1" : int(input("Enter your parent contact number :")),
            "PrntMOBILE2" : int(input("Enter your optional parent contact number :")),
            "Occupation" : input("Enter your parents occupation:")
        }
        print(f"Note down your Hostel id. i.e :- {stuinfo['Hostel_id']}")
        stuinfo["Parent_info"] = prntinfo

        Hostel.data.append(stuinfo)
        
        Hostel.__update()
        
    def payfee(self):
        hostel_id = input("Enter your Hostel ID :")
        pin = int(input("enter your PIN :"))
        userdata = [i for i in Hostel.data if i["Hostel_id"] == hostel_id and i["PIN"] == pin]
        if userdata == False:
            print("Student not found")
        else:
            amount = int(input("Enter amount you want to pay:"))
            userdata[0]['Fees_paid'] += amount
            Hostel.__update()
        print("Fees paid succesfully.")
        print(f"Thank you {chr(128591)}")   
        
    def studetails(self):
        hostel_id = input("Enter your Hostel ID :")
        pin = int(input("enter your PIN :"))
        userdata = [i for i in Hostel.data if i["Hostel_id"] == hostel_id and i["PIN"] == pin]
        if userdata == False:
            print("Student not found")
        else:
            print("\n" + "="*30)
            print("STUDENT DETAILS")
            print("="*30)
            for i in userdata[0]:
                print(f"{i} : {userdata[0][i]}")
    def updatedetails(self):
        hostel_id = input("Enter your Hostel ID :")
        pin = int(input("enter your PIN :"))
        userdata = [i for i in Hostel.data if i["Hostel_id"] == hostel_id and i["PIN"] == pin]
        if userdata == False:
            print("Student not found")
        else:
            print("Fill the details which you want to change otherwise press ""ENTER"" key  to skip... ")
            newdata = {
            "Name" : input("Enter student Name:"),
            "age" : int(input("Enter student's current or running age:")),
            "mobileno" : int(input("Enter contact numbeer of student:")),
            "e-mail" : input("Enter student's e-mail address :"),
            "std" : input("Enter student's current studying class: "),
            "Address" : input("Enter your permanent adress :"),
            "PIN" : int(input("Set 4 digit PIN for access your account :")),   
            }         
            if newdata["Name"] == "":
                newdata["Name"] = userdata[0]["Name"]
            
            if newdata["age"] == "":
                newdata["age"] = userdata[0]["age"]
            
            if newdata["mobileno"] == "":
                newdata["mobileno"] = userdata[0]["mobileno"]
            
            if newdata["e-mail"] == "":
                newdata["e-mail"] = userdata[0]["e-mail"]
                
            if newdata["std"] == "":
                newdata["std"] = userdata[0]["std"]
            
            if newdata["Address"] == "":
                newdata["Address"] = userdata[0]["Address"]
            
            if newdata["PIN"] == "":
                newdata["PIN"] = userdata[0]["PIN"]
            
            newdata["Hostel_id"] = userdata[0]["Hostel_id"]
            newdata["Hostel_Name"] = userdata[0]["Hostel_Name"]
            newdata["Fees_paid"]  = userdata[0]["Fees_paid"] 
            
            for i in newdata:
                if newdata[i] == userdata[0][i]:
                    continue
                else:
                    userdata[0][i] = newdata[i]
        Hostel.__update()
        print("your data updated succesfully...")
    def removestudent(self):
        hostel_id = input("Enter your Hostel ID :")
        pin = int(input("enter your PIN :"))
        userdata = [i for i in Hostel.data if i["Hostel_id"] == hostel_id and i["PIN"] == pin]
        if userdata == False:
            print("Student not found")
        else:
            check = input("Enter 'y' for Remove Student and 'n' for stor process : ")
            if check.lower() == "n":
                print("Student not removed")
            elif check.lower() == "y":
                index = Hostel.data.index(userdata[0])
                Hostel.data.pop(index)
                print("Student removed succesfully.")
                Hostel.__update()
            else:
                print("Invalid input")
                
        
student = Hostel()

print("Press 1 for add new student :")
print("Press 2 for pay Fees :")
print("Press 3 for see details :")
print("Press 4 for update details :")
print("Press 5 for delete or remove student :")

res = int(input("Give your response :"))

if res == 1:
    student.createaccount()
elif res == 2:
    student.payfee()
elif res == 3:
    student.studetails()
elif res == 4:
    student.updatedetails()
elif res == 5:
    student.removestudent()
else:
    print("Invalid Input") 