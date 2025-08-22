person = {"name": "Tanishq", "age": 14}

def get_job(person):
    return person.get("job", "No job assigned")  # Safe, Pythonic

print(get_job(person))
