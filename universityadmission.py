print("When asked for typing alphabets, please use lowercase letters, and only yes or no except \nfor name")
name = input("What is your name? ")
age = int(input("What is your age? "))
gender = input("What is your gender(male, female, other)? ")
clas12_percent = int(input("What is your class 12 percentage(Please don't write a percentage,\njust a number out of 100)? "))
exam = int(input("What was your score in entrance exam out of 100? "))
income = int(input("What is your annual family income? "))
international = input("Are you an international student? ")
docs = input("Have you submitted all required documents? ")
sports = input("Do you belong to Sports Quota? ")
player = input("Are you a national level player? ")
certify = input("Do you have a disability certificate? ")
required_percent = 75
required_exam = 60
if certify == "yes":
    required_exam = required_exam - 10
if player == "yes" and sports == "yes":
    required_percent = required_percent - 10
    required_exam = required_exam - 10
if gender == "female" and exam <= 95:
    exam = exam + 5
elif gender == "female" and exam > 95:
    exam = 100
if sports == "yes" and certify == "yes":
    print("Special committee review required")
    exit()
if age < 16 or age > 25:
    print("Your application is rejected due to age policies")
    exit()
if docs == "no": 
    print("Application incomplete")
    exit()
if international == "yes":
    pro = input("Since you are an international student, did you pass the English\nProficiency Test? ")
    if pro == "no":
        print("Application rejected due to language policies")
        exit()
def whole():
    if exam < required_exam:
        print("Application rejected due to low entrance exam marks, minimum was\n",required_exam)
    if clas12_percent >= 95 and exam >= 90 and income < 300000:
        state = "Full Scholarship"
    elif clas12_percent >= 90 and exam >= 80 and income < 600000:
        state = "Partial Scholarship"
    else:
        state = "Admission Only"
    print("Your admission status is", state)
    print("Your final entrance marks are", exam)
    if state == "Full Scholarship":
        print("We selected you for Full Scholarship because your class 12 percentage is 95 or more,")
        print("and your entrance exam marks are 90 or more, while your annual family income is bellow")
        print("3,00,000")
    elif state =="Partial Scholaship":
        print("We selected you for Partial Scholarship because your class 12 percentage is 90 or more,")
        print("and your entrance exam marks are 80 or more, while your annual family income is bellow")
        print("600000")
    elif state == "Admission Only":
        print("We selected you for normal admission because you did not accomplish the criterias for")
        print("scholarship")
    e = "Eligibility criteria: "
    if pro == "yes":
        e = e+"International student, "
    if sports == "yes":
        e = e + "Sports Quota, "
    if player == "yes":
        e = e + "National Level player, "
    if certify == "yes":
        e = e + "Disable"
    print(e)
print()
print()
print() 
whole()