# FILE NAME - mfa_simulator.py

# NAME: Max Perrin
# DATE: 10/26/25
# BRIEF DESCRIPTION:  Simulates generating and using backup mfa security codes



# 1. Make sure you fill out the comments above
# 2. Write your code in the proper spot
# 3. Be sure to answer the Reflection Questions and Attestation below
# 4. The Sample Output has been included in this code for your convenience


import random


########## ENTER YER CODE BELOW THIS LINE ##########










########### END YER CODE ABOVE THIS LINE ###########

seed = int(input("ENTER SEED FOR SIMULATION: "))
random.seed(seed)

print("\n===============================")
print("  SIMULATING CODE GENERATION   ")
print("===============================\n")

codes = []
for i in range(10):
    code = random.randint(100000, 999999)
    codes.append(code)
    print(f"Backup code: {code}")

print("\n===============================")
print("     SIMULATING CODE USE       ")
print("===============================\n")

print(f"You have {len(codes)} codes remaining.")
user_code = int(input("Enter a valid code: "))
print()

if user_code in codes:
    print("Access Granted\n")
    codes.remove(user_code)
    print(f"You have {len(codes)} codes remaining.\n")
    for c in codes:
        print(f"Backup code: {c}")
else:
    print("Access Denied")








########################################
#          SAMPLE OUTPUT
########################################

'''
ENTER SEED FOR SIMULATION: 33

===============================
  SIMULATING CODE GENERATION   
===============================

Backup code: 698032
Backup code: 275378
Backup code: 762944
Backup code: 344546
Backup code: 956690
Backup code: 981604
Backup code: 390760
Backup code: 602233
Backup code: 783524
Backup code: 658550

===============================
     SIMULATING CODE USE       
===============================

You have 10 codes remaining.
Enter a valid code: 123456

Access Denied
'''


'''
ENTER SEED FOR SIMULATION: 33

===============================
  SIMULATING CODE GENERATION   
===============================

Backup code: 698032
Backup code: 275378
Backup code: 762944
Backup code: 344546
Backup code: 956690
Backup code: 981604
Backup code: 390760
Backup code: 602233
Backup code: 783524
Backup code: 658550

===============================
     SIMULATING CODE USE       
===============================

You have 10 codes remaining.
Enter a valid code: 344546

Access Granted

You have 9 codes remaining.

Backup code: 698032
Backup code: 275378
Backup code: 762944
Backup code: 956690
Backup code: 981604
Backup code: 390760
Backup code: 602233
Backup code: 783524
Backup code: 658550
'''


'''
ENTER SEED FOR SIMULATION: 0

===============================
  SIMULATING CODE GENERATION   
===============================

Backup code: 985440
Backup code: 503958
Backup code: 894772
Backup code: 541001
Backup code: 142450
Backup code: 371493
Backup code: 636110
Backup code: 609532
Backup code: 524604
Backup code: 921872

===============================
     SIMULATING CODE USE       
===============================

You have 10 codes remaining.
Enter a valid code: 985440

Access Granted

You have 9 codes remaining.

Backup code: 503958
Backup code: 894772
Backup code: 541001
Backup code: 142450
Backup code: 371493
Backup code: 636110
Backup code: 609532
Backup code: 524604
Backup code: 921872
'''




########################################
#          REFLECTION QUESTIONS
########################################

'''

1. This program had multiple steps - what was the hardest for you?

The hardest part for me was managing the list of backup codes after one was used






'''



########################################
#            ATTESTATION
########################################

'''
It is critical in this class that you understand the concepts as we explore them because
those concepts are required understanding for entry level programming. Reliance on resources
like AI and internet sites like Chegg, CourseHero, StackOverflow, and general Google results
may impede your understanding. Please rate how well you understand the concepts in this lab: 

[ ] I understand very little about this lab.
[ ] I am about 50/50 on this lab; I get parts of it but not the whole picture.
[ X ] I pretty much get it.
[ ] I'm solid. Totally got it.

'''