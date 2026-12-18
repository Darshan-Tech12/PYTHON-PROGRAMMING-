title = "\t\tREPORT CARD"
print(title)

scl_name= "Bhadra Institute of Management Science Studies"
print(scl_name)

std_name = input("\nStudent name:  ")
reg_no = int(input("Register no:  "))

sub_1= "\nPython programming "
marks_1 = 95


sub_2 = "Artificial Inteligence"
marks_2 = 91


sub_3 = "Software Engineering"
marks_3 = 80


sub_4 = "Cloud Computing"
marks_4 = 76


sub_5 = "java programming"
marks_5 = 82


final = "\nTotal Marks:  "
score = marks_1+marks_2+marks_3+marks_4+marks_5


part = "Percentage: "
total = 500
percent = (score/total)*100

print("-----------------------------------------------")
print(f"{'Subject':<25}{'Marks':>6}")
print("-----------------------------------------------")

print(sub_1+"      "+str(marks_1))
print(f"{sub_2:<25}{marks_2:>9}")
print(f"{sub_3:<25}{marks_3:>4}")
print(f"{sub_4:<25}{marks_4:>6}")
print(f"{sub_5:<25}{marks_5:>6}")
print("-----------------------------------------------")
print(f"{final:<25} {score:>5}/500")
print(f"{part:<25}{percent:>5}%")
print("_____________________________")

