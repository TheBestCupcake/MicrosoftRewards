from selenium import webdriver #Main
from selenium.webdriver.common.keys import Keys #Addon which simulates keyboard inputs
from selenium.webdriver.common.by import By #used to find elements on a page by certain types, id/name/class etc
from selenium.webdriver.support.wait import WebDriverWait #Allows the page to wait for an element to exist before proceeding
from selenium.webdriver.support import expected_conditions as EC #Specifies the condition to end the wait
import time
import random
from random_word import RandomWords

username_input = input('Username: ')
password_input = input('Password: ')

search_number = 0
search_list = ["unlock", "walk", "smash", "pizza hut", "finnish flag", "vannoss", "vanos", "vanoss", "mercy x genji", "gency", "mercy x mccree", "mccree x ashe", "mccree x mercy fanart", "mercy pocket", "who is best to pocket with mercy", "is mccree good to pocket with mercy", "hu tao x traveller", "hu tao x furina", "furina x traveller", "valorant", "valorant yoru", "sage", "sage valorant", "sage x yoru valorant", "sage x yoru fanart", "yshtolda", "yshtola", "yshtola x warrior of light", "yshtola fanart", "hu tao cosplay", "hu tao cosplay thighs", "thighjob", "dark and darker cleric", "dark and darker cleric guide"]
list_length = len(search_list)

word = RandomWords()

points_tuple = (0, 0)

driver = webdriver.Chrome()


def go_to_points():
    driver.get("https://rewards.bing.com/pointsbreakdown") #Goes back to rewards page



#Check the number of points
def check_points():
    #Checks the current points as soon as the class name is available.
    current_points = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "pointsDetail.c-subheading-3.ng-binding"))
        )
    points = current_points.text #Converts to a string
    current = points.split()[0]
    maximum = points.split()[-1]

    return(current, maximum)


def search_from_list(search_num, list_len):
    search_word = word.get_random_word()

    driver.get("https://www.bing.com/search") #Opens a new tab
    time.sleep(10)
    search_bar = driver.find_element(By.ID, "sb_form_q") #ID for search bar.
    search_bar.clear()
    search_bar.send_keys(search_word) #Searches for the current index in the search_list
    search_bar.send_keys(Keys.RETURN)


    
#Opens the browser to Microsoft rewards on the points breakdown page.
#This will redirect to the login page then will go back to points after logging in
go_to_points()

#To log in

#WebDriverWait waits up to 10 seconds for the page to load and then immediately inputs the given username into the text box using the ID.
username = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "i0116"))
        )
username.send_keys(username_input)
username.send_keys(Keys.RETURN)

#Does the same thing but with the password
password = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "i0118"))
        )
password.send_keys(password_input) 
password.send_keys(Keys.RETURN) 

#Does the same thing but clicks the accept key.
sign_in_button = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "acceptButton"))
        )
sign_in_button.send_keys(Keys.RETURN)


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

