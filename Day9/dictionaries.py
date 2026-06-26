dict = {
    "red":"apple",
     123:"grape",
    "yellow":3
}

print(dict["red"]) #Retrieve value through key

print(dict[123]) #Retrieve value through key

print(dict["yellow"]) #Retrieve value through key


dict["pink"] = "dress" #Add an item in dictionary

print(dict)

dict[123] = "orange" #Edit an item in dictionary

print(dict)


for key in dict: #Looping through a dictionary
    print(key)
    print(dict[key])


dict.clear() #To wipeout an existing dictionary OR dict = {}

print(dict)


travel_log = {
    "France": ["Paris", "Lille", "Rennes"],      #Nesting list in dictionary
    "Germany": ["Stuttgart", "Berlin", "Hamburg"]
}

print(travel_log["France"][1])    #Accessing values


nested_list = ["A", "B", ["1", "2", "3"]] #Nesting List in List

print(nested_list[2][1])


travel_log = {
    "France": {           
        "cities_visited": ["Paris","Lille","Rennes"],    #Nesting list inside dictionary inside dictionary
        "total_visits": 12  
    },      
    "Germany":{
        "cities_visited": ["Stuttgart", "Berlin", "Hamburg"],
        "total_visits": 5
    } 
}


print(travel_log["Germany"]["cities_visited"][2])