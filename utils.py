import re                                #built-in regular expressions module

def is_valid_email(email):                #defines a function named is_valid_email that takes one parameter called email. This parameter will be the string entered by the user, and the function’s job is to check whether this string follows a valid email pattern.
    pattern = r"^\w+@\w+\.(com|org|edu|net)$"  #creates a variable called pattern that stores a regular expression. The r before the string means it is a raw string, so Python does not treat backslashes (\) as special escape characters.
    return re.search(pattern, email) is not None 

#uses the re.search() function to check whether the given email matches the pattern. If a match is found anywhere in the string, re.search() returns a match object; if no match is found, it returns None.