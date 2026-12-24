def calculator():
    print("সহজ পাইথন ক্যালকুলেটর (বের হতে 'q' চাপুন)")
    print("-" * 45)

    while True:
        choice = input("অপারেটর বেছে নিন (+, -, *, /) অথবা q: ").strip()

        if choice.lower() == "q":
            print("ধন্যবাদ! ক্যালকুলেটর বন্ধ করা হলো।")
            break

        if choice not in ("+", "-", "*", "/"):
            print("ভুল অপারেটর! অনুগ্রহ করে +, -, *, / অথবা q দিন।\n")
            continue

        try:
            num1 = float(input("প্রথম সংখ্যা দিন: "))
            num2 = float(input("দ্বিতীয় সংখ্যা দিন: "))
        except ValueError:
            print("অনুগ্রহ করে বৈধ সংখ্যা দিন।\n")
            continue

        if choice == "+":
            result = num1 + num2
        elif choice == "-":
            result = num1 - num2
        elif choice == "*":
            result = num1 * num2
        elif choice == "/":
            if num2 == 0:
                print("শূন্য (0) দিয়ে ভাগ করা যায় না!\n")
                continue
            result = num1 / num2

        print(f"ফলাফল: {num1} {choice} {num2} = {result}\n")


if __name__ == "__main__":
    calculator()
