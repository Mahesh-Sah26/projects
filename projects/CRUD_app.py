import sqlite3
connection=sqlite3.connect("crud_file.db")
cursor=connection.cursor()
def create_table():
    create_table_query="""
        CREATE TABLE IF NOT EXISTS students(
        roll_no INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        address TEXT,
        phone TEXT UNIQUE,
        email TEXT
        
        );
    """
    try:
        cursor.execute(create_table_query)
        print("Table is created successfully!")
    except Exception as e:
        print("Error occured during creating table")
        print(e)
create_table()

def insert_data():
    roll_no=int(input("Enter roll no: "))
    name=input("Enter name: ")
    address=input("Enter Address: ")
    phone=input("Enter phone: ")
    email=input("Enter email: ")
    insert_query="""
        INSERT INTO students (roll_no,name,address,phone,email) VALUES (?,?,?,?,?);
    """
    cursor.execute(insert_query,(roll_no,name,address,phone,email))
    connection.commit()
    print("Data is inserted successfully!")



def update():
    roll_no=int(input("Enter roll_no you want to update detail: "))
    new_name=input("Enter New Name: ")
    if new_name:
        update_name="""
                UPDATE students SET name=? WHERE roll_no=?;
            """
        cursor.execute(update_name,(new_name,roll_no))
    new_address=input("Enter New Address: ")
    if new_address:
        update_address="""
                UPDATE students SET address=? WHERE roll_no=?;
            """
        cursor.execute(update_address,(new_address,roll_no))
    new_phone=input("Enter New Phone: ")
    if new_phone:
        update_phone="""
                UPDATE students SET phone=? WHERE roll_no=?;
            """
        cursor.execute(update_phone,(new_phone,roll_no))
    new_email=input("Enter New Email: ")
    if new_email:
        update_email="""
                UPDATE students SET email=? WHERE roll_no=?;
            """
        cursor.execute(update_email,(new_email,roll_no))
    connection.commit()
    print(f"Data of Roll NO {roll_no} is updated successfully!")


def read_data():
    cursor.execute("SELECT * FROM students;")
    details=cursor.fetchall()
    print("---All Users---")
    print("Roll_No | Name | Address |   Phone     |       Email  ")
    print("--------------------------------------------------------")
    for row in details:
        print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]}")
    connection.commit()


def delete_data():
    roll_no=int(input("Enter Roll no you want to delete detail: "))
    decision=input(f"Are you sure want to delete user {roll_no}? (y/n): ")
    if decision=='y' or decision == 'Y':
        cursor.execute("DELETE FROM students WHERE roll_no=?;",(roll_no,))
        connection.commit()
        print(f"Data of roll no {roll_no} is deleted successfully!")

def main():

    while True:
        print("================================")
        print("          CRUD APP: ")
        print("================================")
        print("1.Add User: \n2.Show All Users: \n3.Update User: \n4.Delete User: \n5.Exit: ")
        print("================================")
        choice=int(input("Enter your choice (1-5): "))
        match choice:
            case 1:  
                print("---Add New User---")
                insert_data()
            case 2:
                read_data()
            case 3:
                update()
            case 4:
                read_data()
                delete_data()
            case 5:
                print("Exit point: ")
                break
            case _:
                print("Please enter valid choice: ")
if __name__=="__main__":
    main()



   