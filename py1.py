def add_to_disct(name, lastname, ncode, grade):
    user_dict = {
        "name": name,
        "lastname": lastname,
        "ncode": ncode,
        "grade": grade
    }

    print("dictionery:")
    print(user_dict)

    user_list = list(user_dict.values())

    print("list:")
    print(user_list)
    
def get_user_info():
    name = input("name: ")
    lastname = input("lastname: ")
    ncode = input("ncode: ")
    grade = input("grade: ")

    add_to_disct(name, lastname, ncode, grade)

get_user_info()