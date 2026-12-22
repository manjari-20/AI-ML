print("===Car FAULT DIAGNOSE EXPERT SYSTEM===")
battery=input("is battery working properly(yes/no)")
fuel=input("is available (yes/no)")
engine=input("is the engine overheating(yes/no)")
sound=input("is there an unusual noise(yes/no)")
start=input("is the car start(yes/no)")


print("====Diagnose result=====")

#rule 1
if battery=="no":
    print("Problem: battery is weak or dead")
    print("Solution:change or charge")

#rule 2
elif fuel=="no":
    print("Problem: fuel is empty")
    print("solution: refill the fuel tank")

#rule 3
elif engine=="no":
    print("Problem: engine overheat")
    print("Solution: check coolant and radiator")

#rule 4
elif sound=="no":
    print("Problem: engine noise")
    print("Soluton: check engine components")

#rule 5
elif start=="no":
    print("Problem: starter motor problem")
    print("solution: check start motor")

else:
    print("no major car fault detected")