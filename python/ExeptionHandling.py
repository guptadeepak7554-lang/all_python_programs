try:
    balance=5000
    amount=int(input("Efnter to amount withdraw:"))

    if amount>balance:
        raise ValueError("insufficient balance")
    else:
        balance-=amount
        print("withdrawal succecful ramaining balance:",balance)
except ValueError as D:
    print("error:",D)
finally:
    print("Thanks for using our Atm Services.")        