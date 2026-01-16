def read_until_negative():
    try:
        x = int(input("Enter a number (negative to stop): "))
    except EOFError:
        return []
    except ValueError:
        print("Please enter an integer.")
        return read_until_negative()
    if x < 0:
        return []
    rest = read_until_negative()
    return [x] + rest

def main():
    numbers = read_until_negative()
    print("Collected:", numbers)

if __name__ == "__main__":
    main()