from selenium import webdriver #Main
from selenium.webdriver.common.keys import Keys #Addon which simulates keyboard inputs
from selenium.webdriver.common.by import By #used to find elements on a page by certain types, id/name/class etc
from selenium.webdriver.support.ui import WebDriverWait #Allows the page to wait for an element to exist before proceeding
from selenium.webdriver.support import expected_conditions as EC #
import time
import random

username_input = input('Username: ')
password_input = input('Password: ')

driver = webdriver.Chrome()

search_number = 0
search_list = ["unlock", "walk", "smash", "pizza hut", "finnish flag", "vannoss", "vanos", "vanoss", "mercy x genji", "gency", "mercy x mccree", "mccree x ashe", "mccree x mercy fanart", "mercy pocket", "who is best to pocket with mercy", "is mccree good to pocket with mercy", "hu tao x traveller", "hu tao x furina", "furina x traveller", "valorant", "valorant yoru", "sage", "sage valorant", "sage x yoru valorant", "sage x yoru fanart", "yshtolda", "yshtola", "yshtola x warrior of light", "yshtola fanart", "hu tao cosplay", "hu tao cosplay thighs", "thighjob", "dark and darker cleric", "dark and darker cleric guide"]
list_length = len(search_list)

points_tuple = (0, 0)


def go_to_points():
    driver.get("https://rewards.bing.com/pointsbreakdown") #Goes back to rewards page



#Check the number of points
def check_points():
    time.sleep(5)
    current_points = driver.find_element(By.CLASS_NAME, "pointsDetail.c-subheading-3.ng-binding")
    points = current_points.text #Converts to a string
    current = points.split()[0]
    maximum = points.split()[-1]

    return(current, maximum)


def search_from_list(search_num, list_len):
    index_number = search_num % list_len

    driver.get("https://www.bing.com/search?q=1") #Opens a new tab
    time.sleep(10)
    search_bar = driver.find_element(By.ID, "sb_form_q") #ID for search bar.
    search_bar.clear()
    search_bar.send_keys(search_list[index_number]) #Searches for the current index in the search_list
    search_bar.send_keys(Keys.RETURN)


    
#Opens the browser to Microsoft rewards on the points breakdown page.
#This will redirect to the login page then will go back to points after logging in
go_to_points()

#To log in
time.sleep(3) #Sleep so page can load
username = driver.find_element(By.ID, "i0116") #ID for username
username.send_keys(username_input) #Inputs a username
username.send_keys(Keys.RETURN) #Presses Enter
time.sleep(2) #Sleep so password can load

password = driver.find_element(By.ID, "i0118") #ID for Password
password.send_keys(password_input) #Inputs password
password.send_keys(Keys.RETURN) #Presses Enter
time.sleep(2)

sign_in_button = driver.find_element(By.ID, "acceptButton") #ID For accept button
sign_in_button.send_keys(Keys.RETURN) #Presses Enter

points_tuple = check_points() #sets initial tuple to compare with for loop

while(points_tuple[0] < points_tuple[1]):
    random_wait_time = random.randint(20,60)
    time.sleep(random_wait_time)
    search_from_list(search_number, list_length)
    search_number += 1
    
    time.sleep(5)
    
    go_to_points()
    points_tuple = check_points()
    print(points_tuple[0])
    print(points_tuple[1])
    if(points_tuple[0] < points_tuple[1]):
        print("NOT BIGGER")

driver.close()

