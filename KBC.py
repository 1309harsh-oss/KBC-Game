import time

Questions =[
    ['Q1: MS Dhoni born in which state?',['A: Bihar','B: MP','C: Uttar Pradesh', 'D: Punjab']],
    ['Q2: Currently MS Dhoni is playing for which Team?',['A: SRH','B: CSK','C: MI', 'D: KKR']],
    ['Q3: Which Country has won the T-20 World Cup?',['A: China','B: Russia','C: USA', 'D: India']],
    ['Q4: Which country defeated south africa in T-20 world cup?',['A: Japan','B: India','C: Zimbabwe', 'D: Australia']]
]
money = 0
while True:
    print('This question contains: 1000rs')
    print(Questions[0][0])
    print(Questions[0][1])
    print("Enter the option: ")
    a = input().upper()
    if a == 'A':
        money = money + 1000
        print('Yay! You won Rs: ',money)
    else:
        print('Wrong Answer')
        print('You won Rs: ',money)
        break
    time.sleep(2)

    print('This question contains: 5000rs')
    print(Questions[1][0])
    print(Questions[1][1])
    print("Enter the option: ")
    a = input().upper()
    if a == 'B':
        money = money + 5000
        print('Yay! You won Rs: ', money)
    else:
        print('Wrong Answer')
        print('You won Rs: ',money)
        break
    time.sleep(2)

    print('This question contains: 10000rs')
    print(Questions[2][0])
    print(Questions[2][1])
    print("Enter the option: ")
    a = input().upper()
    if a == 'D':
        money = money + 10000
        print('Yay! You won Rs: ', money)
    else:
        print('Wrong Answer')
        print('You won Rs: ', money)
        break
    time.sleep(2)

    print('This question contains: 20000rs')
    print(Questions[3][0])
    print(Questions[3][1])
    print("Enter the option: ")
    a = input().upper()
    if a == 'B':
        money = money + 20000
        print('Yay! You won Rs: ', money)
    else:
        print('Wrong Answer')
        print('You won Rs: ', money)
        break

    break