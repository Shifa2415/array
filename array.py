def main():
    try:
        numbers = list(map(int, input("Enter scores separated by comma: ").split(',')))
        total = sum(numbers)
        average = total / len(numbers)

        print("Scores :", numbers)
        print("Sum     :", total)
        print("Average :", average)

    except Exception as e:
        print("Error:", e)

main()