def get_user(name, age):
    return {
        "name": name,
        "age": age
    }

user = get_user("Rahul", 20)

print(user["name"])