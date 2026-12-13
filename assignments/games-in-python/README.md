# 📘 Assignment: Hangman Game

## 🎯 Objective

Build a classic word-guessing game using Python strings, loops, conditionals, and user input.

## 📝 Tasks

### 🛠️ Set Up the Game State

#### Description
Prepare the words and variables needed to start a new Hangman game.

#### Requirements
Completed program should:

- Use a predefined list of words.
- Randomly select one word from the list.
- Initialize a collection to track guessed letters.
- Initialize a counter for incorrect guesses and set a maximum number of attempts.

### 🛠️ Implement the Game Loop

#### Description
Use a loop to accept guesses, update the game state, and display the player's progress until the game ends.

#### Requirements
Completed program should:

- Prompt the player to enter a letter.
- Show the hidden word as underscores with guessed letters revealed, such as `_ _ t _ o _`.
- Track each incorrect guess and display the number of attempts remaining.
- End when the player guesses every letter in the word or runs out of attempts.
- Display a win message when the player succeeds and a lose message when the player runs out of attempts.
