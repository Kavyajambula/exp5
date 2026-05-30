def is_palindrome(word:str)->bool:
    new_word = word.lower().replace(" ","")
    return new_word==new_word[::-1]
if __name__ == "__main__":
    word = input("Enter word ")
    if(is_palindrome(word)):
        print("Palindrome")
    else:
        print("Not Palindrome")