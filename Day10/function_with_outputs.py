def format_name(f_name, l_name):    # For documentation of user defined function when hovered after sometime to remember what it does (Also a multiline comment option (not preferred))
    """Take a first and last name and format it   
    to return title case version of the name."""
    formatted_f_name= f_name.title()   # title() to convert a string into tile case (pRaThaM.title() => Pratham)
    formatted_l_name = l_name.title()
    
    return formatted_f_name + " " + formatted_l_name
    
     
print(format_name("praTham","vYAS"))


def format_namee(f_name, l_name):

    if f_name == "" or l_name == "":   #Multiple return values in the same function
        return "Empty values"        

    formatted_f_name= f_name.title()  
    formatted_l_name = l_name.title()
    
    return formatted_f_name + " " + formatted_l_name


# print(format_namee(input("Enter your First name:"), input("enter your Last name:")))