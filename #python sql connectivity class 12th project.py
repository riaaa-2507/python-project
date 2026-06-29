#python sql connectivity class 12th project code
import mysql.connector as my #type:ignore
con=my.connect(host='localhost',user='root',password='DISHADISHA',database='MAGICMART')
if con.is_connected()==False:
    print('Error connecting to mysql database')
cursor=con.cursor()
print('==============================')
C='Y'
while C=='Y' or C=='y':
    print("""READING-1
WRITING-2
SEARCHING-3
UPDATING-4
DELETING-5""")
    print('==============================')
    n=int(input('enter your choice'))
    if n==1:
        print("READING")
        cursor.execute("select * from SOAPS")
        data=cursor.fetchall()
        for row in data:
            print(row)
    elif n==2:
        print('==============================')
        S_type=input('enter soap type')
        S_name=input('enter soap name')
        Price=input('enter price')
        Mft_date=input('enter date of manufacturing')
        Exp_date=input('enter expiry date')
        Fragnance=input('enter soap fragnance')
        print('==============================')
        wr="INSERT INTO SOAPS VALUES('{}','{}',{},'{}','{}','{}')".format(S_type,S_name,Price,Mft_date,Exp_date,Fragnance)
        cursor=con.cursor()
        cursor.execute(wr)
        con.commit()
        print('===INSERTED===')
    elif n==3:
        b="y"
        while b=='y' or b=='Y':
            print('==============================')
            print("1.USING SOAP NAME")
            print("2.USING PRICE")
            print("3.USING S_Type")
            print("4.USING FRAGNANCE")
            x=int(input('enter your choice:'))
            print('==============================')
            if x==1:
                cursor=con.cursor()
                query="select * from SOAPS"
                cursor.execute(query)
                data=cursor.fetchall()
                name=input('enter soap name')
                for i in data:
                    if name in i:
                        print(i)
                        break
                print('==============================')
                else:
                    print('no such record in the table')
            elif x==2:
                cursor=con.cursor()
                query="select * from SOAPS"
                cursor.execute(query)
                data=cursor.fetchall()
                price=float(input('enter soap price'))
                for row in data:
                    if price in row:
                        print(row)
                print('==============================')
            elif x==3:
                cursor=con.cursor()
                query="select * from SOAPS"
                cursor.execute(query)
                data=cursor.fetchall()
                s_type=input('enter soap type you want to search')
                for row in data:
                    if s_type in row:
                        print(row)
                print('==============================')
            elif x==4:
                cursor=con.cursor()
                query="select * from SOAPS"
                cursor.execute(query)
                data=cursor.fetchall()
                fragnance=input('enter soap fragnance:')
                found=False
                for row in data:
                    if fragnance in row:
                        print(row)
                        found=True
                print('=============================')
                if not found:
                    print('no such record in the table')
            else:
                print('INVALID CHOICE')
            print('==============================')
            b=input('Do you want to search more(Y/N):')
            print('==============================')
    elif n==4:
        a='y'
        while a=='y' or a=='Y':
            print('==============================')
            print("1.UPDATE SOAP NAME")
            print("2.UPDATE PRICE")
            print("3.UPDATE MFT_DATE")
            print("4.UPDATE EXP_DATE")
            print('5.UPDATE FRAGNANCE')
            print("6.UPDATE S_type")
            print('==============================')
            x=int(input('Enter your choice:'))
            print('==============================')
            if x==1:
                S_type=input('enter soap type for updating:')
                new=input('enter new soap name')
                up="update SOAPS set S_name='{}' where S_type='{}'".format(new,S_type)
                cursor=con.cursor()
                cursor.execute(up)
                con.commit()
                print('UPDATED')
                print('==============================')
            elif x==2:
                S_type=input('enter soap type for updating:')
                new=input('enter new price:')
                up="update SOAPS set Price={} where S_type='{}'".format(new,S_type)
                cursor=con.cursor()
                cursor.execute(up)
                con.commit()
                print('UPDATED')
                print('==============================')
            elif x==3:
                S_type=input('enter soap type')
                new=input('enter new manufacturing date')
                up="update SOAPS set Mft_date='{}' where S_type='{}'".format(new,S_type)
                cursor=con.cursor()
                cursor.execute(up)
                con.commit()
                print('UPDATED')
                print('==============================')
            elif x==4:
                S_type=input('enter soap type')
                new=input('enter new expiry date')
                up="update SOAPS set Exp_date='{}'where S_type='{}'".format(new,S_type)
                cursor=con.cursor()
                cursor.execute(up)
                con.commit()
                print('UPDATED')
                print('=============================')
            elif x==5:
                S_type=input('enter soap type')
                new=input('enter new fragnance')
                up="update SOAPS set fragnance='{}' where S_type='{}'".format(new,S_type)
                cursor=con.cursor()
                cursor.execute(up)
                con.commit()
                print('UPDATED')
                print('==============================')
            elif x==6:
                S_type=input('enter soap type')
                new=input('enter new soap type')
                up="update SOAPS set S_type='{}' where S_type='{}'".format(new,S_type)
                cursor=con.cursor()
                cursor.execute(up)
                con.commit()
                print('UPDATED')
            print('==============================')
            else:
                print('INVALID CHOICE')
            print('==============================')
            a=input("Do you want to Update more(Y/N):")
            print("updating")
            print('==============================')
    elif n==5:
        S_type=input('enter soap type of which row is to be deleted:')
        delete="delete from SOAPS where S_type='{}'".format(S_type)
        cursor=con.cursor()
        cursor.execute(delete)
        con.commit()
        print('DELETED')
        print('==============================')
    else:
        print('INVALID CHOICE')
        print('==============================')
    C=str(input('do you want to continue(y/n)'))
    print('==============================')
    if C=="n" or "N":
        print("END")
        print('==============================')
