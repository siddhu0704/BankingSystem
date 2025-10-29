import mysql.connector

mysqldb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="bankingsys"
)

cur = mysqldb.cursor()

# Banking Functions 

def create_account():
    name = input("Enter Name: ").strip()
    city = input("Enter City: ").strip()
    phone = input("Enter Phone Number: ").strip()
    try:
        age = int(input("Enter Age: "))
    except:
        print("Enter correct details.")
        return

    sql = "INSERT INTO customers (Name, Age, City, Phone_No) VALUES (%s, %s, %s, %s)"
    val = (name, age, city, phone)
    cur.execute(sql, val)
    mysqldb.commit()
    print("Account created successfully.")

def deposit_amount():
    try:
        acc_no = int(input("Enter Account Number: "))
        deposit = float(input("Enter deposit amount: "))

        sql = "UPDATE customers SET Balance = Balance + %s WHERE Account_No = %s"
        val = (deposit, acc_no)
        cur.execute(sql, val)
        mysqldb.commit()

        if cur.rowcount == 0:
            print("Account not found.")
        else:
            print("Amount added successfully.")
    except:
        print("Enter correct details.")

def withdraw_amount():
    try:
        acc_no = int(input("Enter Account Number: "))

        sql = "SELECT Balance FROM customers WHERE Account_No = %s"
        val = (acc_no,)
        cur.execute(sql, val)
        res = cur.fetchone()

        if not res:
            print("Account doesn't exist.")
            return

        current_balance = res[0]
        print(f"Balance Amount: {current_balance}")

        withdraw = float(input("Enter amount to withdraw: "))

        if withdraw > current_balance:
            print("Insufficient balance.")
        else:
            new_balance = current_balance - withdraw
            sql_update = "UPDATE customers SET Balance = %s WHERE Account_No = %s"
            val_update = (new_balance, acc_no)

            cur.execute(sql_update, val_update)
            mysqldb.commit()
            print(f"Amount withdrawn successfully. New Balance: {new_balance}")
    except:
        print("Enter correct details.")

def show_balance():
    try:
        acc_no = int(input("Enter Account Number: "))

        sql = "SELECT Balance FROM customers WHERE Account_No = %s"
        val = (acc_no,)
        cur.execute(sql, val)
        res = cur.fetchone()

        if res:
            print(f"Balance Amount: {res[0]}")
            print("Amount fetched successfully.")
        else:
            print("Account doesn't exist.")
    except:
        print("Enter correct details.")

def delete_account():
    try:
        acc_no = int(input("Enter Account Number to delete account: "))

        sql = "SELECT * FROM customers WHERE Account_No = %s"
        val = (acc_no,)
        cur.execute(sql, val)
        res = cur.fetchone()

        if not res:
            print("Account doesn't exist.")
        else:
            delete_sql = "DELETE FROM customers WHERE Account_No = %s"
            cur.execute(delete_sql, val)
            mysqldb.commit()
            print("Account deleted successfully.")
    except:
        print("Enter correct details.")

#Main Menu
def main():
    print(" Welcome to the Bank ")
    while True:
        print("\nSelect an option:")
        print("1. Create Account")
        print("2. Deposit Amount")
        print("3. Withdraw Amount")
        print("4. Show Balance")
        print("5. Delete Account")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            create_account()
        elif choice == "2":
            deposit_amount()
        elif choice == "3":
            withdraw_amount()
        elif choice == "4":
            show_balance()
        elif choice == "5":
            delete_account()
        elif choice == "6":
            print("Thank you for using the Bank system.")
            break
        else:
            print("Invalid choice. Please select 1-6.")

    # Close DB connection at end
    cur.close()
    mysqldb.close()

# Run the program
main()
