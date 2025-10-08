import os
os.system ("cls")

print("Svara på frågorna med A, B eller C\n")

points = 0

while True:
    q1=input("1. Vem var världens första programerare?\nA. Grace Hopper\nB. Ada Lovelace\nC. Margaret Hamilton\nSvar:", )
    if q1== "B"or"b":
        print("Rätt!\n")
        points += 1
    else:
        print("Fel\n")


    q2=input("2. Vad användes hålkort till?\nA. Att lagra data i tidiga datorer\nB. Att bygga mobiltelefoner\nC. Att skapa internet\nSvar:",)
    if q2=="A"or"a":
        print("Rätt!\n")
        points += 1
    else:
        print("Fel\n")


    q3=input("3. Vad utvecklade Grace Hopper?\nA. HTML\nB. COBOL\nC. JavaScript\nSvar:",)
    if q3 == "B"or"b":
        print("Rätt!\n")
        points += 1
    else:
        print("Fel\n")
    

    q4=input("4. Vad ledde Margaret Hamilton?\nA. PC-revolutionen\nB. TikTok-appen\nC.Apollo-programmet\nSvar:",)
    if q4== "C"or"c":
        print("Rätt!\n")
        points += 1
    else:
        print("Fel\n")
    

    q5=input("5. Hur förändrades programmering på 1990-talet?\nA. Med webbtekonolgier som HTML\nB. Med hålkort\nC. Med miniräknare\nSvar")
    if q5=="C"or"c":
        print("Rätt!\n")
        points += 1
    else:
        print("Fel\n")
    print(f"Du fick:{points} poäng!")
    
    break