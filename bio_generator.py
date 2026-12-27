name = input("Enter your name: ").strip()
education = input("Enter your education: ")
skills = input("Enter your skills: ")
experience = input("Enter your experience: ")
goal = input("Enter your career goal: ")

intro = f"""
Hello, my name is {name}.
I have completed {education}.
My skills include {skills}.
My experience is {experience}.
My career goal is to become {goal}.
"""

print(intro)
