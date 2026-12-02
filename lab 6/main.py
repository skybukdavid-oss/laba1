from decorator import convert_to_strings

@convert_to_strings
def get_numbers():
    return [10, 20, 30, 40, 50]


def main():
    result = get_numbers()
    print("Результат:", result)


if __name__ == "__main__":
    main()