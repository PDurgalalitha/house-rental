'''
login , register - > owner, tenant, 
owner-
    type
    username (unique)
    name
    mobile
    email
    houses=[
        address
        rent amount
        advance
        notice period
        status(rented / Available)
        rented tenant username
        ]
    wallet amount
    
tenant
    type
    username
    name
    mobile
    email
    rented house
    wallet


owner 
    -> add house -> adress, rent amount, advance, contact(mail, mobile), notice period
    -> view his houses
    -> view tenant details of the rented house
    -> wallet (tenant pays amount to owner will be stored in wallet)
    -> refund amount(advance) will be deducted from owner wallet when tenant vacats the house
tenant 
    -> view houses(table format, show only unrented houses)
    -> select house, contact owner(if mobile given show it. if email given mail him)
    -> wallet (pay money to owner to confirm the rent) -> Add money, pay rent

'''

from validations import isValidMobile, isValidUserName, isValidFullName, isValidEmail, isValidPassword, isValidDoorNo, isNotEmpty,isValidState, isValidPinCode, isGreaterthanZero

class Users():
    def __init__(self):
        self.userDetails={}

    def create_user(self):
        userType=int(input("choose user type 1. Owner 2. Tenant"))
        if userType ==0 or userType >=3:
            print("Please choose valid option")
            return False
        username = input("Enter a unique username: ")
        full_name=input("Enter full name: ")
        email=input("Enter valid email: ")
        mobile=input("Enter Mobile number: ")
        password = input("Enter password: ")
        existing_usernames =  self.userDetails.get(userType, {}).keys()
        checkUName=isValidUserName(existing_usernames, username)
        checkFName=isValidFullName(full_name)
        checkEmail=isValidEmail(email)
        checkMobile=isValidMobile(mobile)
        checkPassword = isValidPassword(password)
        if(checkUName["status"] and checkEmail["status"] and checkFName["status"] and checkMobile["status"] and checkPassword["status"]):
            # if self.userDetails.get(userType) == None:
            #     self.userDetails[userType]=[{"username": username, "fullname": full_name, "email": email, "mobile":mobile, "password": password}]

            # else:
            #     self.userDetails[userType].extend([{"username": username, "fullname": full_name, "email": email, "mobile":mobile, "password": password}])
            # print("User succesfully created", self.userDetails)
            # return True
            if userType not in self.userDetails:
                self.userDetails[userType] = {}

            self.userDetails[userType][username] = {
                "full_name": full_name,
                "email": email,
                "mobile": mobile,
                "password": password,
                "wallet": 0
            }

            print("User successfully created", self.userDetails)
            return True
        else:
            print("-----Enter the valid details------")
            for item in [checkFName, checkUName, checkEmail, checkMobile, checkPassword]:
                if item.get('msg'):
                    print(item.get('msg'))
            print("-----User not Created.Please Try again----")
            return False

    def login(self):
        userType=int(input("Enter user type 1. Owner 2. Tenant"))
        username = input("Enter username: ")
        password = input("Enter password: ")
        if userType not in self.userDetails:
            print("Please create account and try again")
            return {"status": False}
        elif username not in self.userDetails[userType]:
            print("Incorrect username. please enter valid details")
            return {"status": False}
        elif self.userDetails[userType][username]["password"] != password:
            print("Incorrect password. Please try again")
            return {"status": False}
        else:
            print("Successfully logged in")
            self.Loggedusername=username
            self.loggedusertype=userType
            return {"status": True, "userType": userType}

    def logout(self):
        del self.Loggedusername
        del self.loggedusertype
        print("Successfully logged out.")
        return True
        

class Houses(Users):
    def __init__(self, userObj):
        self.userObj = userObj

    def viewUsers(self):
        print(self.userObj.userDetails)

    '''
    address
    rent amount
    advance
    maintaince charges(optional)
    notice period
    status(rented / not)
    rented tenant username
    
    '''
    def AddHouse(self):
        doorNo=input("Enter Door no: ")
        
        address = input("Enter Address: ")
        city = input("Enter city name: ")
        statecode = input("Enter state code: ")
        pincode = input("Enter pin code: ")
        maps=input("Enter location URL: ")
        amount=int(input("Enter rent per month: "))
        advance = int(input("how many months rent do you take for advance ? "))
        notice = int(input("Before how many months should the tenant inform to vacate the house ? "))
        if "houses" not in self.userObj.userDetails[1][self.userObj.Loggedusername]:
                        self.userObj.userDetails[1][self.userObj.Loggedusername]["houses"]  = {}
        if doorNo in self.userObj.userDetails[1][self.userObj.Loggedusername]["houses"].keys():
            print("door number alread existed. Please add another one")
            return False
        checkDNo=isValidDoorNo(doorNo)
        checkAddress = isNotEmpty(address, "Address")
        checkCity = isNotEmpty(city, "city")
        checkState= isValidState(statecode)
        checkPincode=isValidPinCode(pincode)
        checkMaps=isNotEmpty(maps, "Location URL")
        checkAmount = isGreaterthanZero(amount, "Amount")
        checkAdvance= isGreaterthanZero(advance, "Advance")
        checknotice=isGreaterthanZero(notice, "Notice to vacate")
        if (checkDNo["status"] and checkAddress["status"] and checkCity["status"] and checkState["status"] and checkPincode["status"] and checkAdvance["status"] and checkMaps["status"] and
            checkAmount["status"] and checknotice["status"]):
            self.userObj.userDetails[1][self.userObj.Loggedusername]["houses"][doorNo] = {
                "address": address,
                "city": city,
                "statecode": statecode,
                "pincode": pincode,
                "maps": maps,
                "amount": amount,
                "advance": advance,
                "notice": notice,
                "status": "Available"
            }
            print("House successfully added", self.userObj.userDetails)
            return True
        else:
            print("-----Enter the valid details------")
            for item in [checkDNo, checkAddress, checkCity, checkState, checkPincode, checkMaps, checkAmount, checkAdvance, checknotice]:
                if not item["status"]:
                    print(item["msg"])
            print("-----House not added. Please try again------")
            return False
        
    def viewHouse(self):
        houses = self.userObj.userDetails[1][self.userObj.Loggedusername].get("houses")

        if not houses:
            print("No houses available")
            return
        
        print("-" * 10)
        for doorNo, details in houses.items():
            print("\ndoor No:", doorNo)
            print("Address:", details["address"])
            print("City:", details["city"])
            print("State code:", details["statecode"])
            print("Pincode:", details["pincode"])
            print("Rent:", details["amount"])
            print("Advance:", details["advance"])
            print("Notice Period:", details["notice"])
            print("Status: ", details["status"])
            print("-" * 10)


    def viewAllHouses(self):

        all_users = self.userObj.userDetails.get(1, {})
        house_found = False

        for username, userdetails in all_users.items():

            houses = userdetails.get("houses", {})

            for doorNo, details in houses.items():
                if details.get("status")=="Available":
                    house_found = True

                    print("-" * 10)
                    print("Door No:", doorNo)
                    print("Owner:", username)
                    print("Address:", details["address"])
                    print("City:", details["city"])
                    print("State code:", details["statecode"])
                    print("Pincode:", details["pincode"])
                    print("Rent:", details["amount"])
                    print("Advance:", details["advance"])
                    print("Notice Period:", details["notice"])
                    print("Contact:", userdetails["email"], userdetails["mobile"])
                    print("-" * 10)

        if not house_found:
            print("No houses available")
            return False

        return True
    def selectHouse(self):
        doorNo = input("Enter door number: ")
        owners = self.userObj.userDetails.get(1, {})
        for username, user_details in owners.items():
            houses = user_details.get("houses", {})
            if doorNo in houses:
                house = houses[doorNo]
                print("\n--- House Details ---")
                print("Door Number:", doorNo)
                print("Address: ")
                print("Owner Name:", user_details["full_name"])
                print("Rent:", house["amount"], "per month")
                print("Advance:", house["advance"], "months")
                print("Notice Period:", house["notice"], "months")
                c=input("Are you sure you want to rent this house Y/N ? ")
                if c.lower()=="y":
                    wallet = self.userObj.userDetails[self.userObj.loggedusertype][self.userObj.Loggedusername].get("wallet")
                    if wallet >= (house["advance"] * house["amount"]):
                        self.userObj.userDetails[self.userObj.loggedusertype][self.userObj.Loggedusername]["wallet"] = wallet - (house["advance"] * house["amount"])
                        self.userObj.userDetails[self.userObj.loggedusertype][self.userObj.Loggedusername]["rentedhouse"][doorNo] =house
                        self.userObj.userDetails[1][username]['houses'][doorNo]["status"] = "Rented" 
                        self.userObj.userDetails[1][username]['wallet'] = self.userObj.userDetails[1][username]['wallet'] + (house["advance"] * house["amount"])
                        self.userObj.userDetails[1][username]['houses'][doorNo]["tenantusername"] = self.userObj.Loggedusername
                        print("successfully completed the house rent", self.userObj.userDetails)
                        return True
                    else:
                        print("Insufficent balance in your wallet. please add money to confirm the house renting")
                        return False
                else:
                    print("ok! You can view other houses")   
                    return False             

        print("House not found. Please enter a valid door number.")
        return False
    def vacateHouse(self):

        tenant = self.userObj.userDetails[2][self.userObj.Loggedusername]
        rentedHouses = tenant.get("rentedhouse", {})

        if not rentedHouses:
            print("You have not rented any houses.")
            return False

        print("--- Your Rented Houses ---")

        for doorNo, house in rentedHouses.items():
            print(
                "Door Number:", doorNo,
                "| Address:", house["address"],
                "| Rent:", house["amount"]
            )

        doorNo = input("\nEnter door number to vacate: ")

        if doorNo not in rentedHouses:
            print("You have not rented this house.")
            return False

        house = rentedHouses[doorNo]

        confirm = input(
            "Are you sure you want to vacate this house? (Y/N): "
        )
        if confirm.lower() != "y":
            print("House vacating cancelled.")
            return False
        refundAmount = house["advance"] * house["amount"]
        owner_username = None
        for username, owner_details in self.userObj.userDetails.get(1, {}).items():
            if doorNo in owner_details.get("houses", {}):
                owner_username = username
                break
        if owner_username is None:
            print("Owner details not found.")
            return False
        owner = self.userObj.userDetails[1][owner_username]

        owner["houses"][doorNo]["status"] = "Available"
        owner["houses"][doorNo].pop("tenantusername", None)
        tenant["wallet"] = tenant.get("wallet", 0) + refundAmount
        owner["wallet"] = owner.get("wallet", 0) - refundAmount
        del tenant["rentedhouse"][doorNo]

        print("\nHouse successfully vacated!")
        print("Refunded advance:", refundAmount)
        print("Updated tenant wallet:", tenant["wallet"])

        return True





#FeedBack , house reviews, mail communication
class Wallet(Users):
    def __init__(self, userObj):
            self.userObj = userObj
    def viewWallet(self):
            wallet = self.userObj.userDetails[self.userObj.loggedusertype][self.userObj.Loggedusername].get("wallet")
            print("Balance Amount: ", wallet)

    def withDraw(self):
        amount = int(input("Enter amount to withdraw: "))
        wallet = self.userObj.userDetails[self.userObj.loggedusertype][self.userObj.Loggedusername].get("wallet")

        if amount > wallet:
            print("Insufficient balance in the wallet.")
            return False
        else:
            self.userObj.userDetails[self.userObj.loggedusertype][self.userObj.Loggedusername]["wallet"] = wallet - amount 
            print("Sucessfully withdrawn the amount")
            return True
    def Deposit(self):
        amount=int(input("Enter amount to add in your account: "))
        if amount<=0:
            print("Invalid amount. Please try again")
            return False
        wallet = self.userObj.userDetails[self.userObj.loggedusertype][self.userObj.Loggedusername].get("wallet")
        self.userObj.userDetails[self.userObj.loggedusertype][self.userObj.Loggedusername]["wallet"] = wallet + amount 
        print("Sucessfully added the amount.")
        return True
    def PayAdvance(self):
        pass


def main():
    obj=Users()
    houseObj=Houses(obj)
    walletObj=Wallet(obj)
    isLogged ={"status": False}
    while True:
        if not isLogged["status"]:
            choice = int(input("Please Choose your option 1. Register 2. Login: "))
        else: 
            if isLogged["userType"] == 1:
                choice = int(input("please choose your option 1. Add house 2. view houses 3. check wallet 4. Logout"))
            else: 
                choice = int(input("please choose your option 1. View all houses 2. select houses 3. check wallet 4. Vacate house 5. Logout"))
        if choice == 1 and not isLogged["status"]:
            obj.create_user()
        elif choice == 2 and not isLogged["status"]:
            isLogged =  obj.login()
        elif choice == 1 and isLogged["status"] and isLogged["userType"] == 1:
            houseObj.AddHouse()
        elif choice ==2 and  isLogged["status"] and isLogged["userType"] == 1:
            houseObj.viewHouse()
        elif choice ==3 and  isLogged["status"] and isLogged["userType"] == 1:
            while True:
                n=int(input("Please choose your options 1. view balance 2. withdraw Amount"))
                if n==1:
                    walletObj.viewWallet()
                    break
                elif n==2:
                    walletObj.withDraw()
                    break
                else:
                    print("Invalid choice. Please try again")
        
        elif (choice == 4 or choice == 5 ) and isLogged["status"]: 
            obj.logout()
            isLogged["status"]= False

        elif choice ==1 and isLogged["status"] and isLogged["userType"] == 2:
            houseObj.viewAllHouses()
        elif choice ==2 and isLogged["status"] and isLogged["userType"] == 2:
            houseObj.selectHouse()

        elif choice ==3 and isLogged["status"] and isLogged["userType"] == 2:
            while True:
                n=int(input("Please choose your options 1. view balance 2. deposit Amount"))
                if n==1:
                    walletObj.viewWallet()
                    break
                elif n==2:
                    walletObj.Deposit()
                    break
                else:
                    print("Invalid choice. Please try again")
        elif choice ==4 and isLogged["status"] and isLogged["userType"] == 2:
            houseObj.vacateHouse()


main()
