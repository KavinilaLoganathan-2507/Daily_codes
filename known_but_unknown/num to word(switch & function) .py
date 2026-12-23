def get_word(n):
    match n:
        case 0: return "Zero"
        case 1: return "One"
        case 2: return "Two"
        case 3: return "Three"
        case 4: return "Four"
        case 5: return "Five"
        case 6: return "Six"
        case 7: return "Seven"
        case 8: return "Eight"
        case 9: return "Nine"
        case _: return ""


def get_tens(n):
    match n:
        case 2: return "Twenty"
        case 3: return "Thirty"
        case 4: return "Forty"
        case 5: return "Fifty"
        case 6: return "Sixty"
        case 7: return "Seventy"
        case 8: return "Eighty"
        case 9: return "Ninety"
        case _: return ""


def get_teens(n):
    match n:
        case 10: return "Ten"
        case 11: return "Eleven"
        case 12: return "Twelve"
        case 13: return "Thirteen"
        case 14: return "Fourteen"
        case 15: return "Fifteen"
        case 16: return "Sixteen"
        case 17: return "Seventeen"
        case 18: return "Eighteen"
        case 19: return "Nineteen"
        case _: return ""


num = int(input("Enter a number: "))

if num < 0 or num > 999:
    print("Enter a number between 0 and 999")

elif num < 10:
    print(get_word(num))

else:
    result = ""

    if num >= 100:
        result += get_word(num // 100) + " Hundred"
        num %= 100

    if num >= 20:
        result += " " + get_tens(num // 10)
        if num % 10 != 0:
            result += " " + get_word(num % 10)

    elif num >= 10:
        result += " " + get_teens(num)

    elif num > 0:
        result += " " + get_word(num)

    print(result.strip())

#options 

ones = {
    0: "Zero", 1: "One", 2: "Two", 3: "Three",
    4: "Four", 5: "Five", 6: "Six", 7: "Seven",
    8: "Eight", 9: "Nine"
}

teens = {
    10: "Ten", 11: "Eleven", 12: "Twelve",
    13: "Thirteen", 14: "Fourteen", 15: "Fifteen",
    16: "Sixteen", 17: "Seventeen",
    18: "Eighteen", 19: "Nineteen"
}

tens = {
    2: "Twenty", 3: "Thirty", 4: "Forty",
    5: "Fifty", 6: "Sixty", 7: "Seventy",
    8: "Eighty", 9: "Ninety"
}

num = int(input("Enter a number: "))

if num < 10:
    print(ones[num])

elif num < 20:
    print(teens[num])

elif num < 100:
    print(tens[num // 10], ones[num % 10] if num % 10 != 0 else "")

elif num < 1000:
    result = ones[num // 100] + " Hundred"
    rem = num % 100

    if rem >= 20:
        result += " " + tens[rem // 10]
        if rem % 10 != 0:
            result += " " + ones[rem % 10]

    elif rem >= 10:
        result += " " + teens[rem]

    elif rem > 0:
        result += " " + ones[rem]

    print(result)

else:
    print("Enter a number between 0 and 999")
