import re
def validate_email(email):
    """Check if email is valid using regex"""
    pattern = r'^[a-zA-Z0-9]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email)

def main():
    check =True
    while check:
        email = input()
        if validate_email(email):
            check = False
            print ("OK")
            break
        print("WRONG")
main()

