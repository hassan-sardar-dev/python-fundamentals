def student_profile(**kwargs):
    print(f"I am {kwargs.get('name')}, my age is {kwargs.get('age')}, my grade is {kwargs.get('grade')}, and I live in {kwargs.get('city')}.")

student_profile(name="Hassan", age=23, grade="A", city="Lodhran")

