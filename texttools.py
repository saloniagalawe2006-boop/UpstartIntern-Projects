def count_words(sentence):
    words = sentence.split()
    return len(words)


def find_longest_word(sentence):
    words = sentence.split()
    longest = ""
    for word in words:
        word = word.strip(".,!?;:\"'()")
        if len(word) > len(longest):
            longest = word
    return longest


def reverse_sentence(sentence):
    return sentence[::-1]


def is_prime(number):
    if number < 2:
        return False
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    return True


def main():
    print("=== Text and Number Tools ===")

    sentence = input("Enter a sentence: ").strip()
    while sentence == "":
        print("Sentence cannot be empty, try again.")
        sentence = input("Enter a sentence: ").strip()


    while True:
        try:
            number = int(input("Enter a number: "))
            break
        except ValueError:
            print("That is not a whole number, try again.")

    print()
    print("----- Results -----")
    print("Word count   :", count_words(sentence))
    print("Longest word :", find_longest_word(sentence))
    print("Reversed     :", reverse_sentence(sentence))
    if is_prime(number):
        print("Prime check  :", number, "is a prime number")
    else:
        print("Prime check  :", number, "is not a prime number")


main()