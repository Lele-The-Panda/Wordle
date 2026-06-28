## Wordle Game

Hi everyone! This game is a **Wordle** game made in **Python**. Try to guess the hidden 5-letter word in **6 attempts**. This game has coloured letters to show the presence or absence of the letter and has a virtual keyboard to help you see what letters you've used. 

# Features

- Random 5-letter word each game
- Green = Correct letter in the correct position
- Yellow = Correct letter in the wrong position
- Red = Letter is not in the word
- Keyboard showing used letters with colour
- Optional hint after the 3rd guess
- Tracks:
    - Games played
    - Games won
    - Current win streak
    - Best win streak
- Saves statistics automatically using a ***json*** file

## How to run

1.  Download or clone the project.
2.  Open a terminal in the project folder.
3.  Install Colorama:
	*pip install colorama*
4.  Run the game:
	*python wordle.py*

## A few things to note

- Only **5-letter words** are accepted as guesses.
- The word list is built into the program, so only **those words** can be selected as answers.
- Player stats are saved in a file named "**streak.json**". Deleting this file will reset all saved statistics.
- The game uses colours to display feedback, so the terminal should support ANSI colours (provided by the "**colorama**" library).
- The hint given after the third guess reveals a random letter from the answer. It **may not** always be very helpful.
- The current version **does not fully handle repeated letters** in the same way as the official Wordle game.


## Enjoy

Hope you enjoy my game, Have fun :))))