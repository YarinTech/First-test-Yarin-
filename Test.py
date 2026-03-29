
#Question 1 Grade Input Program
    #Make list
    #While loop check the conditions
    #add try excepts
    #add to list in the while loop
    #do calcs after exiting while loop

def process_grades():
    valid_grades = []
    while True:
        user_input = input("Enter grade: ")
        try:
            grade = int(user_input)
        except ValueError:
            print("Invalid input, skip")
            continue
        if grade == -999:
            if len(valid_grades) < 10:
                print("Need at least 10 valid grades. Keep entering.")
                continue
            else:
                break
        if grade < 0 or grade > 100:
            print("Not in range, skip")
            continue
        valid_grades.append(grade)
    num_grades = len(valid_grades)
    average = sum(valid_grades) / num_grades
    highest = max(valid_grades)
    print(f"\nNumber of valid grades: {num_grades}")
    print(f"Class average: {average}")
    print(f"Highest grade: {highest}")

#try func
# process_grades()





#Question 2

#Def func
    #check if list is empty
    #sort list
    #Check if Zogi or Iezogi
    #calc depending on what result and return

def find_median(numbers: list) -> float:
    if not numbers:
        return 0.0
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    if n % 2 != 0:
        return float(sorted_nums[n // 2])
    else:
        middle1 = sorted_nums[n // 2 - 1]
        middle2 = sorted_nums[n // 2]
        return float((middle1 + middle2) / 2)

#Try
# print(find_median([3, 1, 4, 1, 5]))
# print(find_median([7, 2, 10, 9]))
# print(find_median([42]))



#Question 3


#Def func
    #Split text
    #Make an empty result
    #Use For to run on the splited words
    #Check the word
    #Result = per type

def snake_to_camel(text: str) -> str:
    words = text.split('_')
    result = ""
    for i in range(len(words)):
        current_word = words[i]
        if i == 0:
            result = result + current_word
        else:
            result = result + current_word.capitalize()
    return result

#try
#print(snake_to_camel("hello_python"))





#Qustion 4


#def func
    #Make a list to save words
    #Duplicate check false from start
    #While loop inside coditions
    #add words after every check
    #print if false or true

def detect_duplicates():
    entered_strings = []
    has_duplicates = False
    while True:
        user_input = input("Enter string: ")
        if user_input == 'quit':
            break
        clean_word = user_input.lower()
        if clean_word in entered_strings:
            has_duplicates = True
        entered_strings.append(clean_word)
    if has_duplicates:
        print("There were duplicates")
    else:
        print("There were no duplicates")

#try
#detect_duplicates()





#Question 5

#Def func
    #Set list for everyword
    #run and change all words
    #check words if they duplicate
    #save amouts of duplicates and count it
    #compare if certin word is the most used
    #print and return

def most_common_word(story: tuple[str, ...]) -> str:
    all_words = []
    for line in story:
        clean_line = line.lower()
        clean_line = clean_line.replace('.', ' ')
        clean_line = clean_line.replace(',', ' ')
        clean_line = clean_line.replace('-', ' ')
        words = clean_line.split()
        for word in words:
            all_words.append(word)
    max_word = ""
    max_count = 0
    checked_words = []
    for word in all_words:
        if word not in checked_words:
            current_count = all_words.count(word)
            if current_count > max_count:
                max_count = current_count
                max_word = word
            checked_words.append(word)
    print(max_word)
    print(f"{max_count} times")
    return max_word

#try
#example_1 = ("hello world", "hello there today is sunday", "weekend is fun", "yes it is")
#most_common_word(example_1)













