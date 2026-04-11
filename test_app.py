from utils import is_valid_email
#This imports the is_valid_email function from utils.py.
#The purpose is to test whether this function works correctly for different inputs.

#defines a test function. When using testing tools like pytest, any function starting with test_ is automatically recognized and executed as a test.
def test_email():
    #checks whether the function returns True for a valid email. The assert keyword means “this condition must be true.”
    #If it is false, Python raises an error, indicating the test failed.
    assert is_valid_email("test@gmail.com")
    #checks the opposite case. It ensures that an invalid email returns False.
    #The not keyword flips the result, so the assertion passes only if the function correctly identifies it as invalid.
    assert not is_valid_email("invalid-email")