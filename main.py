# This Section is Copied at the beginning of any GUI Project
import matplotlib.pyplot as plt
import numpy as np
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5 import uic  # Connects the GUI layout (from Qt Designer) with the Python code dynamically
from PyQt5.QtGui import QIcon, QPixmap

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import pyqtgraph
import sys
import os
import Icons_rc
import shutil


# Database Important Libraries
import sqlite3

# Creating Database or test it
try:
    with  open('.\\database\\inventory.db','r') as checkFile:
        pass
    # # test
    # with sqlite3.connect('.\\database\\inventory.db') as databaseFile:
    #   cur = databaseFile.cursor()
    #   cur.execute('SELECT * FROM user_list')
    #   print(cur.fetchall())
except Exception as e:
    print("Database doesn't exist , Creating a new database . . .")
    with  open('.\\database\\inventory.db', 'x') as checkFile:
        pass
    databaseFile = sqlite3.connect('.\\database\\inventory.db')
    cur = databaseFile.cursor()
    for query in tuple(
        '''
        -- Creating Tables 

CREATE TABLE role(
    id INT PRIMARY KEY NOT NULL,
    name VARCHAR(20)

);$

CREATE TABLE category(
    id INT PRIMARY KEY NOT NULL,
    name VARCHAR(20)
);$

CREATE TABLE user_list(
    id INT PRIMARY KEY NOT NULL,
    username VARCHAR(20),
    password VARCHAR(16),
    fname VARCHAR(20),
    lname VARCHAR(20),
    birthday DATE,
    role_id INT ,
    image   VARCHAR(40),
    verify  INT DEFAULT 0,
    FOREIGN KEY (role_id) REFERENCES role(id) ON DELETE SET NULL
);$

CREATE TABLE report(
    id INT PRIMARY KEY NOT NULL,
    type VARCHAR(20),
    report_date DATE,
    user_id INT ,
    FOREIGN KEY (user_id) REFERENCES user_list(id) ON DELETE SET NULL
);$

CREATE TABLE product (
    sku INT PRIMARY KEY NOT NULL,
    name VARCHAR(20),
    price DECIMAL(10,2),
    qty INT ,
    cat_id INT,
    image   VARCHAR(40), 
    emp_id  INT, 
    FOREIGN KEY (cat_id) REFERENCES category(id) ON DELETE CASCADE
    FOREIGN KEY (emp_id) REFERENCES user_list(id) ON DELETE CASCADE
);$

CREATE TABLE order_list(
    id INT PRIMARY KEY NOT NULL,
    status VARCHAR(20),
    order_date DATE,
    qty INT,
    user_id INT,
    FOREIGN KEY (user_id) REFERENCES user_list(id) ON DELETE SET NULL
);$

CREATE TABLE detail_list(
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    qty INT,
    total_value DECIMAL(10,2),
    PRIMARY KEY(order_id,product_id)
);$
        '''.split('$')) :
        cur.execute(query)

    print(cur.fetchall())
    databaseFile.commit()
    databaseFile.close()

class sqlCommand:
    def insertEntry(self,table,entry):  # Works fine
        with sqlite3.connect(".\\database\\inventory.db") as databaseFile:
            cur = databaseFile.cursor()
            cur.execute(f'INSERT INTO {table} VALUES{entry};')
            databaseFile.commit()

    def deleteEntry(self,table,primaryKey): # Works fine
        with sqlite3.connect(".\\database\\inventory.db") as databaseFile:
            cur = databaseFile.cursor()
            # To get the primary key of the table
            cur.execute(f"PRAGMA table_info({table});")
            colList = cur.fetchall()
            prim = colList[0][1]
            for colItem in colList:
                if colItem[5] > 0:
                    prim = colItem[1]
                else:
                    continue
            cur.execute(f'DELETE FROM {table} WHERE {prim} = {primaryKey};')
            databaseFile.commit()

    def updateEntry(self,table,primaryKey,column,data): # Works fine
        with sqlite3.connect(".\\database\\inventory.db") as databaseFile:
            cur = databaseFile.cursor()
            # To get the primary key of the table
            cur.execute(f"PRAGMA table_info({table});")
            colList = cur.fetchall()
            prim = colList[0][1]
            for colItem in colList:
                if colItem[5] > 0:
                    prim = colItem[1]
                else:
                    continue
            attributeList = [item[1] for item in colList]
            attributetype = [item[2] for item in colList]
            if 'VAR' in attributetype[attributeList.index(column)] or 'DATE' in attributetype[attributeList.index(column)]:
                query = f'UPDATE {table} SET {column} = \'{data}\' WHERE {prim} = {primaryKey};'
            else:
                query = f'UPDATE {table} SET {column} = {data} WHERE {prim} = {primaryKey};'
            cur.execute(query)
            databaseFile.commit()

    def selectEntry(self,table,primaryKey): # Works fine
        outputRecord = []
        with sqlite3.connect(".\\database\\inventory.db") as databaseFile:
            cur = databaseFile.cursor()
            # To get the primary key of the table
            cur.execute(f"PRAGMA table_info({table});")
            colList = cur.fetchall()
            prim = colList[0][1]
            for colItem in colList:
                if colItem[5] > 0:
                    prim = colItem[1]
                else:
                    continue
            cur.execute(f'SELECT * FROM {table} where {prim} = {primaryKey};')
            outputRecord=[item for item in cur.fetchone()]
            databaseFile.commit()
        return outputRecord

    def searchEntry(self,table,colKey,colValue=0,listBool=False): # Works fine
        outputRecord = []
        with sqlite3.connect(".\\database\\inventory.db") as databaseFile:
            cur = databaseFile.cursor()

            # To get the primary key of the table
            cur.execute(f"PRAGMA table_info({table});")
            colList = cur.fetchall()
            prim = colList[0][1]
            for colItem in colList:
                if colItem[5] > 0:
                    prim = colItem[1]
                else:
                    continue

            attributeList = [item[1] for item in colList]
            attributetype = [item[2] for item in colList]
            if 'VAR' in attributetype[attributeList.index(colKey)] or 'DATE' in attributetype[attributeList.index(colKey)]:
                query = f'SELECT * FROM {table} where {colKey} = \'{colValue}\';'
            else:
                if colValue != -1:
                    query = f'SELECT * FROM {table} where {colKey} = {colValue};'
                else:
                    query = f'SELECT * FROM {table} ORDER BY {colKey} DESC;'
            cur.execute(query)
            try:
                if listBool == False:
                    outputRecord=[item for item in cur.fetchone()]
                else:
                    outputRecord = cur.fetchall()
            except Exception as e:
                outputRecord = None
            databaseFile.commit()
        return outputRecord

    def displayTable(self,table): # Works fine
        with sqlite3.connect(".\\database\\inventory.db") as databaseFile:
            cur = databaseFile.cursor()
            # To get the primary key of the table
            cur.execute(f"PRAGMA table_info({table});")
            colList = cur.fetchall()
            prim = colList[0][1]
            for colItem in colList:
                if colItem[5] > 0:
                    prim = colItem[1]
                else:
                    continue
            tableDetail = cur.execute(f"SELECT * FROM {table} ORDER BY {prim}")
            print([ item[0] for item in tableDetail.description])
            flag = True
            outputTable = cur.fetchall()
            for i in outputTable:
                flag = False
                print(i)
            print('None') if flag == True else print(' ')
            return outputTable


try:
    # Enter Manager Data
    pass
except Exception as e:
    pass

try:
    current_user = sqlCommand().selectEntry('user_list',1)
except Exception as e:
    current_user = None

"""
MainWindow Class:
Purpose    : used to ease dealing with GUI windows and customization of the GUI
Attributes : None
Methods    : None
"""
class MainWindow(QMainWindow):
    def __init__(self,path):
        super().__init__()
        uic.loadUi(path, self)  # Load main window UI

def checkAccountlogin(username,password,window):
    global current_user
    output = sqlCommand().searchEntry('user_list','username',username)
    if output == None:
        print("username Not found")
        msg = QMessageBox()
        msg.setWindowIcon(QIcon("./Img/profileDefault.png"))
        msg.setText("Username Not Found")
        msg.setWindowTitle("Username Error")
        msg.setIcon(msg.Icon.Warning)
        msg.exec_()
    else :
        if output[2] == password :
            print("Correct Password")
            current_user = output
            # Path
            current_file_path = sys.path[0]
            cur_path = current_file_path + "\\"
            image_path = cur_path + "Img\\Profiles\\" + current_user[-2]
            displayProfileImg(window, image_path)
            if output[-1] == 1:
                msg = QMessageBox()
                msg.setWindowIcon(QIcon("./Img/profileDefault.png"))
                msg.setText("Welcome Back")
                msg.setWindowTitle("User Found")
                msg.setIcon(msg.Icon.Information)
                msg.exec_()
                openDashboard(window)
            else:
                msg = QMessageBox()
                msg.setWindowIcon(QIcon("./Img/profileDefault.png"))
                msg.setText("This user account isn't verified yet , Contact your manager!")
                msg.setWindowTitle("Unverified User")
                msg.setIcon(msg.Icon.Information)
                msg.exec_()

        else:
            print("Wrong Password , try again")
            msg = QMessageBox()
            msg.setWindowIcon(QIcon("./Img/profileDefault.png"))
            msg.setText("Wrong Password , try again")
            msg.setWindowTitle("Incorrect Password")
            msg.setIcon(msg.Icon.Critical)
            msg.exec_()

def signInFunction(window,cur_path):
    adminPass = '123456'
    try:
        entry = sqlCommand().searchEntry('user_list','id',-1)
        user_id = entry[0]+1
    except Exception as e:
        user_id = 0
    fname        = window.fnameText.text()
    lname        = window.lnameText.text()
    verifyBool   = 1
    # Retrieved after browsing image using browse button else default
    profileImg   = window.imgText.text()
    if profileImg == '':
        profileImg = "profileDefault.png"
        window.profileImage.setStyleSheet("border-image: url(:/ProfilePics/Profiles/profileDefault.png) 0 0 0 0 stretch stretch;")

    dateofbirth  = window.DOB.text()

    username     = window.username.text()
    if sqlCommand().searchEntry('user_list','username',username) != None:
        print("username already exist")
        msg = QMessageBox()
        msg.setWindowIcon(QIcon("./Img/profileDefault.png"))
        msg.setWindowTitle("Username Already Exist")
        msg.setText("- Try another username\n- Try to login to this username")
        msg.setIcon(msg.Icon.Warning)
        msg.exec_()
    else:
        password     = window.password.text()
        if len(password) < 8:
            print("Too short password")
            msg = QMessageBox()
            msg.setWindowIcon(QIcon("./Img/profileDefault.png"))
            msg.setWindowTitle("Short Password")
            msg.setText("- Try a longer password with 8 or more characters")
            msg.setIcon(msg.Icon.Critical)
            msg.exec_()
        elif len(password) > 16:
            print("Too long password")
            msg = QMessageBox()
            msg.setWindowIcon(QIcon("./Img/profileDefault.png"))
            msg.setWindowTitle("Long Password")
            msg.setText("- Try a shorter password with 16 or less characters")
            msg.setIcon(msg.Icon.Critical)
            msg.exec_()
        else:
            roleFlag = False
            role = window.roleDropbox.currentText()
            role_id = window.roleDropbox.currentIndex()
            if role == 'Manager':
                ok = False
                text, ok = QInputDialog.getText(window, 'Input Dialog', 'Admin Password:')
                if ok and text == adminPass:
                    print(f'User entered: {text}')
                    roleFlag = True
                else:
                    window.roleDropbox.setCurrentText('Choose Role')
                    print('Input cancelled.')
                    msg = QMessageBox()
                    msg.setWindowIcon(QIcon("./Img/profileDefault.png"))
                    msg.setWindowTitle("Verification")
                    msg.setText("Incorrect admin password , You aren't the manager")
                    msg.setIcon(msg.Icon.Critical)
                    msg.exec_()
                    roleFlag = False
            elif role == 'Employee':
                msg = QMessageBox()
                msg.setWindowIcon(QIcon("./Img/profileDefault.png"))
                msg.setWindowTitle("Verification")
                msg.setText("Your Account is suspended waiting for Manager verification")
                msg.setIcon(msg.Icon.Warning)
                msg.exec_()
                verifyBool = 0
                roleFlag = True
            else:
                msg = QMessageBox()
                msg.setWindowIcon(QIcon("./Img/profileDefault.png"))
                msg.setWindowTitle("Signed In Successfully")
                msg.setText(f"Welcome to Our Inventory Management System , Mr/Mrs {fname} {lname}")
                msg.setIcon(msg.Icon.Information)
                msg.exec_()
                roleFlag = True
            if roleFlag == True:
                print("Sign In Successfully")
                print("Information :")
                print(f""" 
                      ID            : {user_id}
                      Name          : {fname} {lname}\n
                      Date of Birth : {dateofbirth}\n
                      Username      : {username}\n
                      Password      : {password}\n
                      Role          : {role}\n
                      """)
                entry = (user_id,username,password,fname,lname,dateofbirth,role_id,profileImg,verifyBool)
                sqlCommand().insertEntry('user_list',entry)
                sqlCommand().displayTable('user_list')
                openProfile(window,cur_path)
            else:
                pass

def displayProfileImg(window, imagePath):
    # To display an image in Frame (Note: you must create Qlabel item in the frame before this)
    # Remove current image
    window.profileImage.setStyleSheet("border-radius:0px;")
    # Load the image into a QPixmap
    pixmap = QPixmap(imagePath)  # Replace with your image path

    # Set the pixmap to the QLabel
    window.image_label.setPixmap(pixmap)

    # Optionally, scale the image to fit the label
    window.image_label.setScaledContents(True)

    # Resize label to fit the frame
    window.image_label.resize(window.profileImage.width(), window.profileImage.height())

    # Make label visible
    window.image_label.setVisible(True)

def browseImg(window,cur_path):
    fname = QFileDialog.getOpenFileName( window,'Open file',cur_path + '\\Img\\Profiles\\')
    imagePath = fname[0]
    if '/Img/Profiles/' not in imagePath:
        try:
            shutil.copy(imagePath, cur_path + '\\Img\\Profiles\\')
        except Exception as e:
            print("Already Exist")
    if imagePath:
        imagePath = cur_path + '\\Img\\Profiles\\' + fname[0].split('/')[-1]
        window.imgText.setText(fname[0].split('/')[-1])
        displayProfileImg(window,imagePath)

def viewEmployee(window,cur_path):
    print("Item Clicked" +  str(window.empList.currentRow()))
    selectedEmp = sqlCommand().selectEntry('user_list',window.empList.cellWidget(window.empList.currentRow(),0).text())
    image_path =  cur_path + "Img\\Profiles\\" + selectedEmp[-2]
    displayProfileImg(window, image_path)
    window.idEdit.setText(str(selectedEmp[0]))
    window.nameEdit.setText(selectedEmp[3] + " " + selectedEmp[4])
    window.dateEdit.setText(str(selectedEmp[5]))
    window.statusCombo.setCurrentIndex(selectedEmp[-1]+1)


    pass

def addEmployFunction(window,cur_path):
    selectedEmp = sqlCommand().selectEntry('user_list',
                                           window.empList.cellWidget(window.empList.currentRow(), 0).text())
    selectedEmp[-1] = window.statusCombo.currentIndex()-1
    selectedEmp[5]  = window.dateEdit.toPlainText()

    sqlCommand().updateEntry('user_list',selectedEmp[0],'verify',selectedEmp[-1])
    sqlCommand().updateEntry('user_list', selectedEmp[0], 'birthday', str(selectedEmp[5]))

    msg = QMessageBox()
    msg.setText("Employee Added Successfully")
    msg.setWindowTitle("Employees Management")
    msg.setIcon(msg.Icon.Information)
    msg.exec_()

    sqlCommand().displayTable('user_list')
    displayEmployeeList(window, cur_path)

def displayEmployeeList(window,cur_path):
    rowNum = 0
    window.empList.setRowCount(0)  # Clear existing rows (Recommended before filling)
    for item in sqlCommand().searchEntry("user_list", 'role_id', 2, True):
        # 1. Insert a new row at the current rowNum index
        window.empList.insertRow(rowNum)

        # 2. Set cell widgets in the newly inserted row (rowNum)
        window.empList.setCellWidget(rowNum, 0, QLabel(str(item[0])))

        # Assuming item[3] is first name and item[4] is last name
        window.empList.setCellWidget(rowNum, 1, QLabel(item[3] + " " + item[4]))

        # item[-1] is the last element, assumed to be the verification status (Boolean)
        window.empList.setCellWidget(rowNum, 2, QLabel("Verified" if item[-1] else 'Not Verified'))

        # 3. Increment the row counter for the next iteration
        rowNum += 1
    rowNum = 0

def openSigIn(window,cur_path):
    global app

    # window.productButton.setStyleSheet("background-color:cyan;")
    # Switch window from Main Window to Task Manager Window
    ProfileWindow = window
    uic.loadUi(cur_path + "GUI\\SignIn.ui", ProfileWindow)
    ProfileWindow.signinButton.clicked.connect(lambda : signInFunction(window,cur_path))
    ProfileWindow.imgBrowse.clicked.connect(lambda : browseImg(window,cur_path))
    ProfileWindow.loginButton.clicked.connect(lambda: openProfile(window, cur_path))
    # Create a QLabel to display the image
    if "window.image_label" in locals():
        pass
    else:
        window.image_label = QLabel(window.profileImage)
        window.image_label.setVisible(False)
    # Display Task Manager Window
    ProfileWindow.show()
    app.exec_()

    print("Open Sign In")

def openProfile(window,cur_path):
    global app , current_user

    # window.productButton.setStyleSheet("background-color:cyan;")
    # Switch window from Main Window to Task Manager Window
    ProfileWindow = window
    uic.loadUi(cur_path + "GUI\\Profile.ui", ProfileWindow)

    # Functions for side menu
    ProfileWindow.loginButton.clicked.connect(lambda: checkAccountlogin(ProfileWindow.username.text(),ProfileWindow.password.text(),ProfileWindow))
    ProfileWindow.signinButton.clicked.connect(lambda: openSigIn(ProfileWindow,cur_path))
    # Create a QLabel to display the image
    if "window.image_label" in locals():
        pass
    else:
        window.image_label = QLabel(window.profileImage)
        window.image_label.setVisible(False)
    # Display Task Manager Window
    ProfileWindow.show()
    app.exec_()

    print("Open Profile")


def openProducts(window,cur_path):
    global app , current_user

    role_id = current_user[-3]
    window.productButton.setStyleSheet("background-color:cyan;")
    # Switch window from Main Window to Task Manager Window
    ProductsWindow = window

    if (role_id == 1):
        uic.loadUi(cur_path + "GUI\\Manager UI\\ProductsDisplay.ui", ProductsWindow)
        # Functions for side menu
        window.logoutButton.clicked.connect(lambda : openProfile(window, cur_path))
        ProductsWindow.homeButton.clicked.connect(lambda : openDashboard(window))
        ProductsWindow.productButton.clicked.connect(lambda : openProducts(window,cur_path))
        ProductsWindow.empButton.clicked.connect(lambda : openOrders(window,cur_path))
        ProductsWindow.reportButton.clicked.connect(lambda : openReports(window,cur_path))

    elif (role_id == 2):
        uic.loadUi(cur_path + "GUI\\Employee UI\\ProductsDisplay.ui", ProductsWindow)

        # Functions for side menu
        ProductsWindow.logoutButton.clicked.connect(lambda: openProfile(window, cur_path))
        ProductsWindow.homeButton.clicked.connect(lambda: openDashboard(window))
        ProductsWindow.productButton.clicked.connect(lambda: openProducts(window, cur_path))
        ProductsWindow.orderButton.clicked.connect(lambda: openOrders(window, cur_path))
        ProductsWindow.reportButton.clicked.connect(lambda: openReports(window, cur_path))
    elif (role_id == 3):
        uic.loadUi(cur_path + "GUI\\User UI\\ProductsDisplay.ui", ProductsWindow)

        # Functions for side menu
        ProductsWindow.logoutButton.clicked.connect(lambda: openProfile(window, cur_path))
        ProductsWindow.homeButton.clicked.connect(lambda: openDashboard(window))
        ProductsWindow.productButton.clicked.connect(lambda: openProducts(window, cur_path))
        ProductsWindow.orderButton.clicked.connect(lambda: openOrders(window, cur_path))
        ProductsWindow.reportButton.clicked.connect(lambda: openReports(window, cur_path))

    window.productsList.setIconSize(QSize(400,400))
    window.productsList.setStyleSheet("font-size:18px;")
    for theProduct in sqlCommand().displayTable('product'):
        (SKU,product_name,price,Qty,category_id,image) = theProduct
        category =sqlCommand().selectEntry('category',category_id)[1]
        item = QListWidgetItem(
            QIcon(cur_path + "Img\\Products\\"+image),f"SKU : {SKU} \n{product_name} \nPrice ={price} EGP \n"
                                                      +f" QTY = {Qty} \n {category}")
        window.productsList.addItem(item)


    # Display Task Manager Window
    ProductsWindow.show()
    app.exec_()

    print("Open Products")

def openOrders(window,cur_path):
    global app , current_user

    role_id = current_user[-3]
    # Switch window from Main Window to Task Manager Window
    OrdersWindow = window
    uic.loadUi(cur_path + "GUI\\Manager UI\\Employees.ui", OrdersWindow)
    if (role_id == 1):
        # Functions for side menu
        window.logoutButton.clicked.connect(lambda : openProfile(window, cur_path))
        OrdersWindow.homeButton.clicked.connect(lambda : openDashboard(window))
        OrdersWindow.productButton.clicked.connect(lambda : openProducts(window,cur_path))
        OrdersWindow.empButton.clicked.connect(lambda : openOrders(window,cur_path))
        OrdersWindow.reportButton.clicked.connect(lambda : openReports(window,cur_path))
        displayEmployeeList(window,cur_path)
        OrdersWindow.empList.cellClicked.connect(lambda : viewEmployee(window,cur_path))
        OrdersWindow.addEmp.clicked.connect(lambda : addEmployFunction(window,cur_path))
    elif (role_id == 2):
        uic.loadUi(cur_path + "GUI\\Orders.ui", OrdersWindow)

        # Functions for side menu
        OrdersWindow.logoutButton.clicked.connect(lambda: openProfile(window, cur_path))
        OrdersWindow.homeButton.clicked.connect(lambda: openDashboard(window))
        OrdersWindow.productButton.clicked.connect(lambda: openProducts(window, cur_path))
        OrdersWindow.orderButton.clicked.connect(lambda: openOrders(window, cur_path))
        OrdersWindow.reportButton.clicked.connect(lambda: openReports(window, cur_path))
    elif (role_id == 3):
        uic.loadUi(cur_path + "GUI\\Orders.ui", OrdersWindow)

        # Functions for side menu
        OrdersWindow.logoutButton.clicked.connect(lambda: openProfile(window, cur_path))
        OrdersWindow.homeButton.clicked.connect(lambda : openDashboard(window))
        OrdersWindow.productButton.clicked.connect(lambda : openProducts(window,cur_path))
        OrdersWindow.orderButton.clicked.connect(lambda : openOrders(window,cur_path))
        OrdersWindow.reportButton.clicked.connect(lambda : openReports(window,cur_path))
    # Create a QLabel to display the image
    if "window.image_label" in locals():
        pass
    else:
        window.image_label = QLabel(window.profileImage)
        window.image_label.setVisible(False)
    image_path = cur_path + "Img\\Profiles\\" + current_user[-2]
    displayProfileImg(window, image_path)
    # Display Task Manager Window
    OrdersWindow.show()
    app.exec_()
    print("Open Orders")

def openReports(window,cur_path):
    global app ,current_user

    role_id = current_user[-3]
    # Switch window from Main Window to Task Manager Window
    ReportsWindow = window
    if (role_id == 1):
        uic.loadUi(cur_path + "GUI\\Manager UI\\Reports.ui", ReportsWindow)

        # Functions for side menu
        window.logoutButton.clicked.connect(lambda : openProfile(window, cur_path))
        ReportsWindow.homeButton.clicked.connect(lambda : openDashboard(window))
        ReportsWindow.productButton.clicked.connect(lambda : openProducts(window,cur_path))
        ReportsWindow.empButton.clicked.connect(lambda : openOrders(window,cur_path))
        ReportsWindow.reportButton.clicked.connect(lambda : openReports(window,cur_path))
    elif (role_id == 2):
        uic.loadUi(cur_path + "GUI\\Employee UI\\Reports.ui", ReportsWindow)

        # Functions for side menu
        ReportsWindow.logoutButton.clicked.connect(lambda: openProfile(window, cur_path))
        ReportsWindow.homeButton.clicked.connect(lambda : openDashboard(window))
        ReportsWindow.productButton.clicked.connect(lambda : openProducts(window,cur_path))
        ReportsWindow.orderButton.clicked.connect(lambda : openOrders(window,cur_path))
        ReportsWindow.reportButton.clicked.connect(lambda : openReports(window,cur_path))
    elif (role_id == 3):
        uic.loadUi(cur_path + "GUI\\User UI\\Reports.ui", ReportsWindow)

        # Functions for side menu
        ReportsWindow.logoutButton.clicked.connect(lambda: openProfile(window, cur_path))
        ReportsWindow.homeButton.clicked.connect(lambda : openDashboard(window))
        ReportsWindow.productButton.clicked.connect(lambda : openProducts(window,cur_path))
        ReportsWindow.orderButton.clicked.connect(lambda : openOrders(window,cur_path))
        ReportsWindow.reportButton.clicked.connect(lambda : openReports(window,cur_path))

    x = [i for i in range(0,10)]
    y = [i**2 for i in x]
    ReportsWindow.leftFig.plot(x,y)
    # Display Task Manager Window
    ReportsWindow.show()
    app.exec_()
    print("Open Reports")

def addProductFun(window,cur_path):
    global app ,current_user

    role_id = current_user[-3]
    window.productButton.setStyleSheet("background-color:cyan;")
    # Switch window from Main Window to Task Manager Window
    ProductsWindow = window


    if (role_id == 1):
        uic.loadUi(cur_path + "GUI\\Manager UI\\AddProducts.ui", ProductsWindow)
        # Functions for side menu
        ProductsWindow.empButton.clicked.connect(lambda : openOrders(window,cur_path))
    elif (role_id == 2):
        uic.loadUi(cur_path + "GUI\\Employee UI\\AddProducts.ui", ProductsWindow)
        ProductsWindow.orderButton.clicked.connect(lambda: openOrders(window, cur_path))

    # Functions for side menu
    window.logoutButton.clicked.connect(lambda : openProfile(window, cur_path))
    ProductsWindow.homeButton.clicked.connect(lambda: openDashboard(window))
    ProductsWindow.productButton.clicked.connect(lambda: openProducts(window, cur_path))
    ProductsWindow.reportButton.clicked.connect(lambda: openReports(window, cur_path))
    ProductsWindow.imgBrowse.clicked.connect(lambda : browseImg(window,cur_path))

    # Create a QLabel to display the image
    if "window.image_label" in locals():
        pass
    else:
        window.image_label = QLabel(window.profileImage)
        window.image_label.setVisible(False)
    image_path = cur_path + "Img\\Profiles\\" + "ProductsIcon.png"
    displayProfileImg(window, image_path)
    # Display Task Manager Window
    ProductsWindow.show()
    app.exec_()

    print("Add Product")

def addOrderFun(window, cur_path):
    print("Add Order")

def addReportFun(window, cur_path):
    print("Open Add Report")
    pass

def printfun():
    # Path
    current_file_path = sys.path[0]
    cur_path = current_file_path + "\\"

    print(cur_path + "GUI\\Dashboard.ui")


def openDashboard(windowObj = None):
    global app, current_user
    # Path
    current_file_path = sys.path[0]
    cur_path = current_file_path + "\\"
    role_id = current_user[-3]
    if (windowObj == None):
        # Execute this statement at start of the program
        app = QApplication(sys.argv)
        window = MainWindow(cur_path + "GUI\\Dashboard.ui")  # Load the GUI design
        openProfile(window,cur_path)
        return 0
    else:
        if ( role_id == 1):
            # This statement used to switch from task manager window to main window
            uic.loadUi(cur_path + f"GUI\\Manager UI\\Dashboard.ui", windowObj)
            window = windowObj

            ####################################### Dashboard Initialization ###################################################
            # Display Numbers On Dashboard
            empNumValue = len(sqlCommand().searchEntry("user_list", 'role_id', 2, True))
            userNumValue = len(sqlCommand().searchEntry("user_list", 'role_id', 3, True))
            productNumValue = len(sqlCommand().searchEntry("product", 'sku', -1, True))
            window.empNum.setText(str(empNumValue))
            window.userNum.setText(str(userNumValue))
            window.productNum.setText(str(productNumValue))

            # Functions for side menu
            window.logoutButton.clicked.connect(lambda : openProfile(window, cur_path))
            window.homeButton.clicked.connect(lambda : openDashboard(window))
            window.productButton.clicked.connect(lambda : openProducts(window,cur_path))
            window.empButton.clicked.connect(lambda : openOrders(window,cur_path))
            window.reportButton.clicked.connect(lambda : openReports(window,cur_path))

            # Functions for buttons
            window.AddProduct.clicked.connect(lambda: addProductFun(window,cur_path))
            window.AddEmployee.clicked.connect(lambda: openOrders(window,cur_path))

            # Table Initialization
            for rows,item in enumerate(['1st Employee','2nd Employee','3rd Employee']):
                for cols in range(0,5,1):
                    if window.stockTable.horizontalHeaderItem(cols).text() == 'User ID':
                        ItemDefault = QTableWidgetItem("0000")
                        window.stockTable.setItem(rows, cols, ItemDefault)
                    elif window.stockTable.horizontalHeaderItem(cols).text() == 'Name':
                        ItemDefault = QTableWidgetItem("NULL")
                        window.stockTable.setItem(rows, cols, ItemDefault)
                    elif window.stockTable.horizontalHeaderItem(cols).text() == '# Product Added':
                        ItemDefault = QTableWidgetItem("0")
                        window.stockTable.setItem(rows, cols, ItemDefault)
                    elif window.stockTable.horizontalHeaderItem(cols).text() == '# Client Managed':
                        ItemDefault = QTableWidgetItem("0")
                        window.stockTable.setItem(rows, cols, ItemDefault)
                    else :
                        ItemDefault = QTableWidgetItem("0")
                        window.stockTable.setItem(rows, cols, ItemDefault)
        elif (role_id == 2):
            # This statement used to switch from task manager window to main window
            uic.loadUi(cur_path + f"GUI\\Employee UI\\Dashboard.ui", windowObj)
            window = windowObj

            ####################################### Dashboard Initialization ###################################################

            orderNumValue = len(sqlCommand().searchEntry("order_list", 'id', -1, True))
            reportNum = len(sqlCommand().searchEntry("report", 'user_id', current_user[0], True))
            clientNum = len(sqlCommand().searchEntry("user_list", 'role_id', 3, True))

            window.orderNum.setText(str(orderNumValue))
            window.reportNum.setText(str(reportNum))
            window.clientNum.setText(f'{clientNum}')

            # Functions for side menu
            window.logoutButton.clicked.connect(lambda: openProfile(window, cur_path))
            window.homeButton.clicked.connect(lambda: openDashboard(window))
            window.productButton.clicked.connect(lambda: openProducts(window, cur_path))
            window.orderButton.clicked.connect(lambda: openOrders(window, cur_path))
            window.reportButton.clicked.connect(lambda: openReports(window, cur_path))

            # Functions for buttons
            window.AddProduct.clicked.connect(lambda: addProductFun(window, cur_path))
            window.AddReport.clicked.connect(lambda: addReportFun(window, cur_path))

            # Table Initialization
            for rows, item in enumerate(['1st Client', '2nd Client', '3rd Client']):
                for cols in range(0, 5, 1):
                    if window.stockTable.horizontalHeaderItem(cols).text() == 'Client ID':
                        ItemDefault = QTableWidgetItem("0000")
                        window.stockTable.setItem(rows, cols, ItemDefault)
                    elif window.stockTable.horizontalHeaderItem(cols).text() == 'Order ID':
                        ItemDefault = QTableWidgetItem("NULL")
                        window.stockTable.setItem(rows, cols, ItemDefault)
                    elif window.stockTable.horizontalHeaderItem(cols).text() == 'Report ID':
                        ItemDefault = QTableWidgetItem("NULL")
                        window.stockTable.setItem(rows, cols, ItemDefault)
                    elif window.stockTable.horizontalHeaderItem(cols).text() == 'Client Rate':
                        ItemDefault = QTableWidgetItem("0")
                        window.stockTable.setItem(rows, cols, ItemDefault)
                    else:
                        ItemDefault = QTableWidgetItem("2000-01-01")
                        window.stockTable.setItem(rows, cols, ItemDefault)

        elif (role_id == 3):
            # This statement used to switch from task manager window to main window
            uic.loadUi(cur_path + f"GUI\\User UI\\Dashboard.ui", windowObj)
            window = windowObj

            ####################################### Dashboard Initialization ###################################################
            orderList = sqlCommand().searchEntry("order_list", 'user_id', current_user[0], True)
            orderNumValue = len(sqlCommand().searchEntry("report", 'user_id', current_user[0], True))
            moneyValue = 0
            for i in orderList:
                for j in sqlCommand().searchEntry("detail_list", 'order_id', i[0], True):
                    moneyValue += j[-1]

            window.orderNum.setText(str(orderNumValue))
            window.moneyNum.setText(str(moneyValue))

            # Functions for side menu
            window.logoutButton.clicked.connect(lambda: openProfile(window, cur_path))
            window.homeButton.clicked.connect(lambda: openDashboard(window))
            window.productButton.clicked.connect(lambda: openProducts(window, cur_path))
            window.orderButton.clicked.connect(lambda: openOrders(window, cur_path))
            window.reportButton.clicked.connect(lambda: openReports(window, cur_path))

            # Functions for buttons
            window.AddReport.clicked.connect(lambda: addReportFun(window, cur_path))
            window.AddOrder.clicked.connect(lambda: addOrderFun(window, cur_path))

            # Table Initialization
            for rows, item in enumerate(['1st Order', '2nd Order', '3rd Order']):
                for cols in range(0, 5, 1):
                    if window.stockTable.horizontalHeaderItem(cols).text() == 'Order ID':
                        ItemDefault = QTableWidgetItem("0000")
                        window.stockTable.setItem(rows, cols, ItemDefault)
                    elif window.stockTable.horizontalHeaderItem(cols).text() == 'Status':
                        ItemDefault = QTableWidgetItem("NULL")
                        window.stockTable.setItem(rows, cols, ItemDefault)
                    elif window.stockTable.horizontalHeaderItem(cols).text() == 'Qty':
                        ItemDefault = QTableWidgetItem("0")
                        window.stockTable.setItem(rows, cols, ItemDefault)
                    elif window.stockTable.horizontalHeaderItem(cols).text() == 'Total Value':
                        ItemDefault = QTableWidgetItem("0")
                        window.stockTable.setItem(rows, cols, ItemDefault)
                    else:
                        ItemDefault = QTableWidgetItem("2000-01-01")
                        window.stockTable.setItem(rows, cols, ItemDefault)
        # Create a QLabel to display the image
        window.roleLabel.setText(['Manager', 'Employee', 'User'][current_user[-3] - 1])
        window.nameLabel.setText(current_user[3] + " " + current_user[4])
        window.dobLabel.setText(str(current_user[5]))
        if "window.image_label" in locals():
            pass
        else:
            window.image_label = QLabel(window.profileImage)
            window.image_label.setVisible(False)
        image_path = cur_path + "Img\\Profiles\\" + current_user[-2]
        displayProfileImg(window,image_path)
        print(window.title.text())
        # Show GUI window
        window.show()
        # Execute the application loop
        app.exec_()
        # Used for testing to make sure that window is displayed properly
        return window



import numpy as np

def statisticsUsingMat():
    fig, ax = plt.subplots(num=1)
    x = []
    y = []
    fig.set_size_inches(10/2.54,10/2.54)
    ax.set_title('Axes', loc='center', fontstyle='oblique', fontsize=24)
    ax.set_xlabel('Time')
    ax.set_xlim(0,5)
    ln, =ax.plot(x, y)
    ax.set_ylim(0,0.1)
    ax.set_xlim(0,0.1)
    def update(frames):
        T = 0.2
        x.append(frames)
        #y.append(np.sin(frames*(2*np.pi)/T))
        y.append(np.exp(-1*frames))
        ln.set_data(x,y)
        (xmin,xmax) = ax.get_xlim()
        (ymin,ymax) = ax.get_ylim()
        if x[-1] > xmax:
            ax.set_xlim(0,xmax + 0.1)
        if y[-1] < ymin:
            ax.set_ylim(ymin - 0.1, ymax)
        elif y[-1] > ymax :
            ax.set_ylim(ymin, ymax + 0.1)

        return ln
    ani = FuncAnimation(fig,update,frames = np.linspace(0,100,10000),interval=-1)
    plt.show()




if __name__ == "__main__":
    statisticsUsingMat()
    # sqlCommand().displayTable('user_list')
    # openDashboard()

"""
Errors Recorded Not Solved Yet :
    1. Clicking dashboard while dashboard is opened result in application crashing 
"""