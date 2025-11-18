# User Profile Generator
hobbies = []
user_name = input("Enter your name: ")
birth_year_str = input("Enter your birth year: ")
birth_year = int(birth_year_str)
current_age = 2025 - birth_year

while True:
    hobby = input("Enter a favorite hobby or type 'stop' to finish: ")
    if hobby.lower() == 'stop':
        break
    hobbies.append(hobby)

# Functions

# Generate user-age profile based on age
def generate_profile(age):
    if 0 <= age <= 12:
        return "Child"
    elif 13 <= age <= 19:
        return "Teenager"
    elif 20 <= age:
        return "Adult"
    else:
        return "Invalid age"

# Dispay the user profile
def display_profile(name, age, hobbies):
    print("\n------------------------------")
    life_stage = generate_profile(age)
    print(f"Profile Summary for {name}:")
    print(f"Age: {age} ({life_stage})")
    if hobbies:
        print(f"Favorite Hobbies ({len(hobbies)}):")
        for hobby in hobbies:
            print(f"- {hobby}")
    else:
        print("You didn't mention any hobbies.")
    print("------------------------------\n")


# Main Program Logic
life_stage = generate_profile(current_age)
user_profile = {
    "name": user_name,
    "age": current_age,
    "stage": life_stage,
    "hobbies": hobbies
}

display_profile(user_name, current_age, hobbies)