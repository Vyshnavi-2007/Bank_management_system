import json
import datetime
import hashlib
# For accounts.json file
try:
    with open("accounts.json", "r") as file: 
        accounts=json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    accounts={} #accounts dictionary
# Functions which saves or write the updated data to accounts.json file
def save_account():
    with open("accounts.json", "w") as file:
        json.dump(accounts, file, indent=4)
#To read into transaction_history.json file
try:
    with open("transaction_history.json", "r") as file:
        transactions=json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    transactions = {}#transaction dictionary
# Functions which saves or write the updated data to transaction_history.json file
def save_transactions():
    with open("transaction_history.json", "w") as file:
        json.dump(transactions, file, indent=4)

#BankAccount class
class BankAccount():
    #Constructor
    def __init__(self,accounts,transactions):
        self.accounts=accounts
        self.transactions=transactions
    #Displays the deposited amount along with date and time
    def deposit(self,acc_no,amt):
        if amt<=0:
            print("Amount should be positive")
            return
        self.accounts[acc_no]["balance"]+=amt
        self.accounts[acc_no]["transaction"].append(f"{datetime.datetime.now()} , Deposited {amt}")
        print("Deposited successfully!")
        save_account()
    #Displays the withdrawed amount along with date and time
    def withdraw(self,acc_no,amt):
        if amt<=0:
            print("Amount should be positive.")
            return
        if amt > self.accounts[acc_no]["balance"]:
            print("Insufficient Balance.")
        else:
            self.accounts[acc_no]["balance"]-=amt
            self.accounts[acc_no]["transaction"].append(f"{datetime.datetime.now()} , Withdrawn {amt}")
            print("Withdrawn successfully!")
            save_account()
    #Displays the balance by customer name along with date and time
    def show(self,acc_no):
        self.accounts[acc_no]["transaction"].append(f"{datetime.datetime.now()} , Balance checked")
        save_account()
        return self.accounts[acc_no]["balance"]
    #Displays the  transaction details of the cusotmer
    def transaction_details(self,acc_no):
        print(self.accounts[acc_no]["transaction"])
        save_account()
    #Method to transfer certain amount form one person to another person
    def transfer(self,ac1,ac2,amt):
        if ac1 not in self.transactions:
            self.transactions[ac1] = {
                "trans_id": [],
                "time": [],
                "transaction_type": [],
                "amt": []
            }
        if ac2 not in self.transactions:
            self.transactions[ac2] = {
                "trans_id": [],
                "time": [],
                "transaction_type": [],
                "amt": []
            }
        if amt%10!=0:
            print("Amount should be multiples of 10.")
            return
        if self.accounts[ac1]["balance"]<amt:
            print(self.accounts[ac1]["details"] ,"has Insufficient balance.")
            return  
        else:
            self.accounts[ac1]["balance"]-=amt
            self.accounts[ac2]["balance"]+=amt
            '''#self.accounts[ac1]["transaction"].append(f"Sent")
            #self.accounts[ac2]["transaction"].append(f"Received")'''
            txn_id = "TXN"+str(len(self.transactions[ac1]["trans_id"]) + 1)#transaction id
            self.transactions[ac1]["trans_id"].append(txn_id)#Append the transcation id
            self.transactions[ac2]["trans_id"].append(txn_id)
            self.transactions[ac1]["time"].append(f"{datetime.datetime.now()}")#Append time and date of the transaction of ac1
            self.transactions[ac2]["time"].append(f"{datetime.datetime.now()}")#Append time and date of the transaction of ac2
            self.transactions[ac1]["transaction_type"].append(f"Debited")#Append tranaction type
            self.transactions[ac2]["transaction_type"].append(f"Credited")#Append tranaction type
            self.transactions[ac1]["amt"].append(f"{amt}")#Append amount debited
            self.transactions[ac2]["amt"].append(f"{amt}")#Append amount credited

            print(self.accounts[ac2]["details"] , "received money.")#Display if money transferred or not
            save_account()
            save_transactions() #Call and  Save transaction history 
    #Method to calculate interest
    def calculate_interest(self,amt,time,interest):
        return (amt*interest*time)/100
    #Display the last five transactions of the account holder
    def mini_statement(self,acc_no):
        print(self.accounts[acc_no]["transaction"][-5:])
    #Display the summary of the account holder details
    def summary(self,acc_no):
        print("Account:", acc_no)
        print("Name:", self.accounts[acc_no]["details"][1])
        print("Balance:", self.accounts[acc_no]["balance"])
    #Method to display all account holders
    def display_all_accounts(self):
        for acc_no, data in self.accounts.items():
            print(acc_no, "-", data["details"][1])
    #Method to display top five highest balance amount
    def top_five_balance(self):
        sorted_accounts = sorted(
            self.accounts.items(),key=lambda x: x[1]["balance"],
            reverse=True
        )
        for acc_no, data in sorted_accounts[:5]:
            print(acc_no, data["details"][1], data["balance"])

#Variable used to checks logins are valid or not
account_no="-1" 
while True:
    print("1.Create Account")
    print("2.Login")
    print("3.Deposit")
    print("4.Withdraw")
    print("5.Balance")
    print("6.Transaction")
    print("7.transfer amount")
    print("8.Calculate interest")
    print("9.Details of the account holder")
    print("10.Check last five transactions of a particular holder")
    print("11.Display all holders")
    print("12.Top 5 highest balance holders")
    print("13.Unlock the account")
    print("14.Exit")
    print("--------------------------------------------------------------------------------")
    choice=int(input("Enter your choice : ")) # Enter the choice
    try:
        m=BankAccount(accounts,transactions)# m is an object for class BankAccounts
        match choice:
            case 1:
                acc_no=input("Enter the account number : ")# Enter account number
                if acc_no in accounts:#Checks to enter the account numbers uniquely
                    print("Account number already exists!")
                else:
                    name = input("Enter your name: ")
                    customer_names = set()
                    for data in accounts.values():
                        customer_names.add(data["details"][1].lower())
                    if name.lower() in customer_names:
                        print("Customer name already exists!")
                    else:
                        phone=input("Enter your mobile number : ") #Enter mobile number
                        if len(phone)==10 and phone.isdigit(): #checks if phone number is 10 digit or not
                            password=input("Choose your password : ")   #Enter password
                            confirm_pass=input("Re-enter your password : ") # Confirm your password
                            if confirm_pass==password:#check if the password and confirmation password is same or not
                                if len(password)!=4 or not password.isdigit(): # Checks if password is valid or not
                                    print("Enter valid Password!")
                                else:
                                    encrypted_pin=hashlib.sha256(password.encode()).hexdigest() # For security purpose 
                                    balance=int(input("Enter Initial deposit : "))# Enter balance
                                    if balance < 0: # Checks for valid balance entry
                                        print("Balance can't be negative!")
                                    else:
                                        accounts[acc_no]={"password":encrypted_pin,"details":(acc_no,name,phone),"transaction":[],"balance":balance,"locked":False}
                                        transactions[acc_no] = {"trans_id":[],"time":[],"transaction_type":[],"amt":[]}
                                        print("Account created successfully!")
                            else:
                                print("Enter valid password!")
                        else:
                            print("Enter a 10 digit phone number!")
                save_account()
                
                save_transactions()
            case 2:
                attempts=0
                while attempts<3:
                    acc_no = input("Enter account number: ")
                    if acc_no in accounts:
                        pin = input("Enter PIN: ")
                        encrypted_pin = hashlib.sha256(pin.encode()).hexdigest()
                        if accounts[acc_no]["locked"]:
                            print("Contact the customer care for further details!")
                            break
                        if accounts[acc_no]["password"] == encrypted_pin: # compares the encrypted password
                            account_no = acc_no # stores the account number logged in 
                            print("Login successful!")
                            break
                        else:
                            attempts+=1
                            print("Invalid credentials… \nPlease try again…")
                    else:
                        print("Enter a valid account number!")
                        attempts+=1
                if attempts == 3:
                    accounts[acc_no]["locked"] = True
                    save_account()
                    print("Login failed 3 times.")
                    print("Please contact the customer care to unlock your account.")

            case 3:
                try:# Exception created to enter valid amount
                    amt=int(input("Enter amount to be deposited: "))
                    if account_no!="-1":
                        m.deposit(account_no,amt) #calls deposit() method
                    else:
                        print("Login first!")

                except ValueError:  
                    print("Enter valid amount!")

            case 4:
                try:# Exception created to enter valid amount
                    amt=int(input("Enter amount to be withdrawn: "))
                    if account_no!="-1":
                        m.withdraw(account_no,amt)#calls withdraw() method
                    else:
                        print("Login first!")
                except ValueError:
                    print("Enter valid amount!")
            case 5:
                if account_no!="-1":
                    print(m.show(account_no))#calls show() method
                else:
                    print("Login first!")
            case 6:
                account_no2=-1 # to check if the customer is present or not
                cus_name=input("Enter Customer name : ")
                for acc_no,data in accounts.items():
                    if data["details"][1].lower()==cus_name.lower():
                        account_no2=acc_no
                if account_no2!=-1:
                    m.transaction_details(account_no2)#calls transaction_details() method
                else:
                    print("Customer not found!")
            case 7:
                ac2=input("Enter receiver account : ")
                amt=int(input("Enter the amount : "))
                if account_no=="-1": #Checks if the sender is logged in or not
                    print("Login first!")
                elif ac2 not in accounts:
                    print("Receiver not found!")
                else:
                    m.transfer(account_no,ac2,amt) #calls transfer() method
                
            case 8:
                if account_no!="-1":
                    time=int(input("Enter the time : "))
                    rate=float(input("Enter interese rate : "))
                    #Interest calculation
                    print(f"The interest earneed after{time} yrs at {rate} is {m.calculate_interest(accounts[account_no]["balance"],time,rate)}")                
                else:
                    print("Login first!")
            case 9:
                if account_no!="-1":
                    m.summary(account_no) #calls the summary() method
                else:
                    print("Login first!")
            case 10:
                if account_no!="-1":
                    m.mini_statement(account_no) #calls the mini_statement() method
                else:
                    print("Login first!")
            case 11:
                
                m.display_all_accounts()#calls the display_all_accounts() method
            case 12:
                
                m.top_five_balance()#calls the top_five_balance() method

            #to unlock the locked account
            case 13:
                manager_password = input("Enter Manager Password : ")
                manager_pass = hashlib.sha256("ma@1235".encode()).hexdigest() #encrypted manager password
                entered_pass = hashlib.sha256(manager_password.encode()).hexdigest()
                if entered_pass == manager_pass:  #Checks the password is valid or not
                        acc_no = input("Enter account number to unlock: ")

                        if acc_no in accounts:
                            accounts[acc_no]["locked"] = False
                            save_account()
                            print("Account unlocked successfully!")
                        else:
                            print("Account not found!")
                else:
                    print("Invalid Manager Password.")
            case 14:
                save_account() #Exit
                break
            case _:
                print("Invalid choice!") # If choice is invalid
    except ValueError:
        print("Enter a valid choice.")
