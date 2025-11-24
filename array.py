def main():
    try:
        # Input scores
        numbers = list(map(int, input("Enter scores separated by comma: ").split(',')))

        # Sum and average
        total = sum(numbers)
        average = total / len(numbers)

        # Maximum and minimum (ABC branch feature)
        maximum = max(numbers)
        minimum = min(numbers)

        print("Scores  :", numbers)
        print("Sum     :", total)
        print("Average :", average)
        print("Maximum :", maximum)
        print("Minimum :", minimum)

    except Exception as e:
        print("Error:", e)

main()