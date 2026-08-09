while True:
    try:
        print("Enter a Valid Number!")
        x = int(input())
        print("A Valid Number Is Fetched!")
        break
    except ValueError:
        print("No Valid Number! Try Again!")