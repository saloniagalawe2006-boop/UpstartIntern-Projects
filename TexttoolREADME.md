# Text and Number Tools

A small Python script that takes a sentence and a number from the user and prints:
- the word count of the sentence
- the longest word in the sentence
- the sentence reversed
- whether the number is prime or not

 How to run:
 You need Python 3 installed. In the terminal, go to the project folder and run:

## Example
=== Text and Number Tools ===
Enter a sentence: Saloni Is a good girl
Enter a number: 5

----- Results -----
Word count   : 5
Longest word : Saloni
Reversed     : lrig doog a sI inolaS
Prime check  : 5 is a prime number

## What I did

Each job has its own function: count_words, find_longest_word, reverse_sentence and is_prime. The main function reads the input and prints the labelled output.

## Decisions I made

- "Reverse of a sentence" can mean reversing the letters or the order of the words. I reversed the letters (character by character).
- Punctuation is removed from the edges of words, so "fun!" counts as "fun" when finding the longest word.
- If two words have the same length, the first one is shown.
- The program keeps asking again if the sentence is empty or the number is not a whole number.
- Numbers below 2 (0, 1 and negatives) are treated as not prime.
