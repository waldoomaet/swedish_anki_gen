# Create a list of swedish words that would be nice to have anki cards

The idea is simple:

* For regular words: create a simple anki card with a question for the swedish word and an answer for the english word (and the other way around)

* For verbs it might not be that simple

# Plan

1. The words will be in an excel file. Each anki deck will be an excel sheet. For the sake of processing each sheet will be converted to a csv

2. Iterate over each csv and process it:
    * For every row in the current csv we get the swedish word and look for it in the lexicon
    * If it is in the lexicon get the translation as the answer and the mp3 path as a GenericWord
    * Otherwise write the word in some file so we can look it up later. Ignore the word
    * Create a list of GenericWord 
    
    1. With the list of generic words
    * Create a deck
    * Iterate over the words
    * Over each iteration we create a card, download the mp3 and add it to the deck/package

4. Export the package
