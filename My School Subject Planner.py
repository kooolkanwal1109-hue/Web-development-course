card = ("Maya", 9, "B")

print("Student:", card[0])
print("Grade and section:", card[1:3])

monday_list = ["Maths", "Science", "English", "Maths", "Art"]
tuesday_list = ["Maths", "History", "English", "Music", "History"]

monday = set(monday_list)
tuesday = set(tuesday_list)

print("Monday:", len(monday), sorted(monday))

print("Monday:", sorted(monday))
print("Tuesday:", sorted(tuesday))
