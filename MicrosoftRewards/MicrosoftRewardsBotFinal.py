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

word = RandomWords()

points_tuple = (0, 0)

driver = webdriver.Chrome()


def go_to_points():
    driver.get("https://rewards.bing.com/pointsbreakdown") #Goes back to rewards page



#Check the number of points
def check_points():
    element_in_list = 0
    #Checks the current points as soon as the class name is available.
    current_points = WebDriverWait(driver, 30).until(
        EC.presence_of_all_elements_located((By.CLASS_NAME, "pointsDetail.c-subheading-3.ng-binding"))
        )
    points = current_points[element_in_list].text #Converts to a string
    print(points)
    
    current = int(points.split()[0])
    maximum = int(points.split()[-1])

    while(maximum > 91):
        element_in_list += 1
        print(element_in_list)
        points = current_points[element_in_list].text #Converts to a string
        current = int(points.split()[0])
        maximum = int(points.split()[-1])

    return(current, maximum)


def search_from_list():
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

time.sleep(2)

points_tuple = check_points() #sets initial tuple to compare with for loop

while(points_tuple[0] < points_tuple[1]): #Loops until the points reach the maximum
    random_wait_time = random.randint(20,60) #Random time between to prevent bot detection
    time.sleep(random_wait_time)
    search_from_list()
    
    time.sleep(5)

    go_to_points()
    points_tuple = check_points()

print("All Done")
driver.close()

