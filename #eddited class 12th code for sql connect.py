#eddited class 12th code for sql connectivity

import mysql.connector as my #type: ignore

con = my.connect(host='localhost', user='root', password='129320', database='MAGICMART')

if con.is_connected() == False:
    print('Error connecting to mysql database')

cursor = con.cursor()

# ──────────────────────────────────────────────

def read():
    print("READING")
    cursor.execute("select * from SOAPS")
    data = cursor.fetchall()
    for row in data:
        print(row)

def write():
    print('==============================')
    S_type = input('enter soap type')
    S_name = input('enter soap name')
    Price = input('enter price')
    Mft_date = input('enter date of manufacturing')
    Exp_date = input('enter expiry date')
    Fragrance = input('enter soap fragrance')
    print('==============================')
    wr = "INSERT INTO SOAPS VALUES(%s, %s, %s, %s, %s, %s)"
    cursor.execute(wr, (S_type, S_name, Price, Mft_date, Exp_date, Fragrance))
    con.commit()
    print('===INSERTED===')

def search():
    b = "y"
    while b == 'y' or b == 'Y':
        print('==============================')
        print("1.USING SOAP NAME")
        print("2.USING PRICE")
        print("3.USING S_Type")
        print("4.USING FRAGRANCE")
        x = int(input('enter your choice:'))
        print('==============================')

        if x == 1:
            name = input('enter soap name')
            cursor.execute("select * from SOAPS where S_name=%s", (name,))
            data = cursor.fetchall()
            if len(data) == 0:
                print('no such record in the table')
            for row in data:
                print(row)
            print('==============================')

        elif x == 2:
            price = input('enter soap price')
            cursor.execute("select * from SOAPS where Price=%s", (price,))
            data = cursor.fetchall()
            if len(data) == 0:
                print('no such record in the table')
            for row in data:
                print(row)
            print('==============================')

        elif x == 3:
            s_type = input('enter soap type')
            cursor.execute("select * from SOAPS where S_type=%s", (s_type,))
            data = cursor.fetchall()
            if len(data) == 0:
                print('no such record in the table')
            for row in data:
                print(row)
            print('==============================')

        elif x == 4:
            fragrance = input('enter soap fragrance')
            cursor.execute("select * from SOAPS where Fragrance=%s", (fragrance,))
            data = cursor.fetchall()
            if len(data) == 0:
                print('no such record in the table')
            for row in data:
                print(row)
            print('==============================')

        else:
            print('INVALID CHOICE')

        b = input('Do you want to search more(Y/N):')
        print('==============================')

def update():
    a = 'y'
    while a == 'y' or a == 'Y':
        print('==============================')
        print("1.UPDATE SOAP NAME")
        print("2.UPDATE PRICE")
        print("3.UPDATE MFT_DATE")
        print("4.UPDATE EXP_DATE")
        print('5.UPDATE FRAGRANCE')
        print("6.UPDATE S_type")
        print('==============================')
        x = int(input('Enter your choice:'))
        print('==============================')

        if x == 1:
            S_type = input('enter soap type for updating:')
            new = input('enter new soap name')
            up = "update SOAPS set S_name=%s where S_type=%s"
            cursor.execute(up, (new, S_type))
            con.commit()
            print('UPDATED')
            print('==============================')

        elif x == 2:
            S_type = input('enter soap type for updating:')
            new = input('enter new price:')
            up = "update SOAPS set Price=%s where S_type=%s"
            cursor.execute(up, (new, S_type))
            con.commit()
            print('UPDATED')
            print('==============================')

        elif x == 3:
            S_type = input('enter soap type')
            new = input('enter new manufacturing date')
            up = "update SOAPS set Mft_date=%s where S_type=%s"
            cursor.execute(up, (new, S_type))
            con.commit()
            print('UPDATED')
            print('==============================')

        elif x == 4:
            S_type = input('enter soap type')
            new = input('enter new expiry date')
            up = "update SOAPS set Exp_date=%s where S_type=%s"
            cursor.execute(up, (new, S_type))
            con.commit()
            print('UPDATED')
            print('==============================')

        elif x == 5:
            S_type = input('enter soap type')
            new = input('enter new fragrance')
            up = "update SOAPS set Fragrance=%s where S_type=%s"
            cursor.execute(up, (new, S_type))
            con.commit()
            print('UPDATED')
            print('==============================')

        elif x == 6:
            S_type = input('enter soap type')
            new = input('enter new soap type')
            up = "update SOAPS set S_type=%s where S_type=%s"
            cursor.execute(up, (new, S_type))
            con.commit()
            print('UPDATED')
            print('==============================')

        else:
            print('INVALID CHOICE')
            print('==============================')

        a = input("Do you want to Update more(Y/N):")
        print('==============================')

def delete():
    S_type = input('enter soap type of which row is to be deleted:')
    d = "delete from SOAPS where S_type=%s"
    cursor.execute(d, (S_type,))
    con.commit()
    print('DELETED')
    print('==============================')

# ──────────────────────────────────────────────

print('==============================')
C = 'Y'
while C == 'Y' or C == 'y':
    print("""READING-1
WRITING-2
SEARCHING-3
UPDATING-4
DELETING-5""")
    print('==============================')
    n = int(input('enter your choice'))

    if n == 1:
        read()
    elif n == 2:
        write()
    elif n == 3:
        search()
    elif n == 4:
        update()
    elif n == 5:
        delete()
    else:
        print('INVALID CHOICE')
        print('==============================')

    C = str(input('do you want to continue(y/n)'))
    print('==============================')
    if C == "n" or C == "N":
        print("END")
        print('==============================')