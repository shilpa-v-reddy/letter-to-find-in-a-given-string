def get_charcter_length(string):
    count=0
    letter_to_find ="a"

    for letter in string:
        if letter == letter_to_find:
            count = count + 1
    return count
    
def invoke_get_character_length():
    string = 'shilpa'
    result = get_charcter_length(string)
    print(f"found a {result} times in string {string}")

invoke_get_character_length()