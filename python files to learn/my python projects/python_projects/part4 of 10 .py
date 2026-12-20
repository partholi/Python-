def time_duration_calculator_seconds(time1 , time2):
    time_list = []
    time_list.append(time1.split(":"))
    time_list.append(time2.split(":"))

    time1_in_seconds = int(time_list[0][0]) * 3600 + int(time_list[0][1]) * 60 + int(time_list[0][2])
    time2_in_seconds = int(time_list[1][0]) * 3600 + int(time_list[1][1]) * 60 + int(time_list[1][2])
    if time1_in_seconds < time2_in_seconds:
        return time2_in_seconds - time1_in_seconds
    return (time2_in_seconds + (24 * 60 * 60)) - time1_in_seconds

def complexity_analysis(sentence):
    words = sentence.split(" ")
    count_of_words = 0
    total_len = 0
    conjungtion_count = 0
    for word in words:
        count_of_words += 1
        if word.lower() in ['for' ,"and" , "but" ,"or" ,"yet" , "so"]:
            conjungtion_count = conjungtion_count + 1
            continue
        total_len += len(word)
    return total_len / count_of_words, conjungtion_count

def isbn_validator(book_number):
    book_number = book_number.replace("-" , "").replace(" " , "")
    if len(book_number) != 13 or not book_number.isdigit():
        return False

    if not book_number.startswith("978") or not book_number.startswith("978"):
        return False

    sumofdigits = 0
    for index , char in enumerate(book_number):
        if index % 2 == 0:
            sumofdigits += int(char)
            continue
        sumofdigits += int(char) * 3
    if sumofdigits % 10 != 0:
        return False

    return True

def budget_traker(list_of_budget):
    if list_of_budget == []:
        return "There are no transection."
    dict_of_items = {}
    for item in list_of_budget:
        if item[0].lower() not in dict_of_items:
            dict_of_items[item[0].lower()] += int(item[1])

        highest_budget_items  = {}
        #transactions = [("entertainment", 15.00), ("", 15food.00) food = 32, ("transport", 19.00)]

        for key in dict_of_items.keys():
            if key not in highest_budget_items:
                for items in highest_budget_items.keys():
                    if items.lower() == key.lower():
                        highest_budget_items[items] += int(dict_of_items[key])
                    else:
                        if dict_of_items[key] > highest_budget_items[items]:
                            del highest_budget_items[items]
                            highest_budget_items[key] = dict_of_items[key]
                        elif dict_of_items[key] == highest_budget_items[items]:
                            highest_budget_items[key] = dict_of_items[key]




