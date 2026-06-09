reports = []
reviews = []
improvements = []

while True:
    print("\n=== Submission & Review System ===")
    print("1. Submit Report")
    print("2. View Reports")
    print("3. Add Review")
    print("4. View Reviews")
    print("5. Add Improvement Goal")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        report = input("Enter report: ")
        reports.append(report)

    elif choice == "2":
        print(reports)

    elif choice == "3":
        review = input("Enter review: ")
        reviews.append(review)

    elif choice == "4":
        print(reviews)

    elif choice == "5":
        goal = input("Enter improvement goal: ")
        improvements.append(goal)

    elif choice == "6":
        break

    else:
        print("Invalid Choice")