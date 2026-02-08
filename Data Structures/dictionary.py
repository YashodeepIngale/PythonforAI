'''' Use of dictionary
Phone book: name > phone number
Menu: dish > price
User profile: username > user info
'''

def phoneBook(name):
    phone_list = {"Albert":"434342121","Laurel":"34322322323"}
    if name in phone_list:
        print("present",name)


def restaurantMenu(dish):
    menu_list = {"Noodles":120," Fried Rice":200, "Egg": 50}
    if dish in menu_list:
        print("present",dish)


def searchBook(name):
    search_list = {"Tom":'M',"Flourence":'F',"Annie":'F'}
    if name in search_list:
        print("Found :", name)



phoneBook("Laurel")
restaurantMenu("Egg")
searchBook("Annie")