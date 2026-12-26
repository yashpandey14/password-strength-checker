# Password Strength Checker & Generator

A command-line Python tool that rates how strong a password is and generates
secure random passwords. Check any password and get a score out of 100 with
tips to improve it, or generate a new one with the length and character types
you choose. Built for Task 7 of the Ascent Labs Python Programming Internship.

## Features
- Strength score out of 100 with a rating from Very Weak to Very Strong
- Improvement tips, such as "Add numbers" or "Use at least 8 characters"
- Detects very common passwords like `password` and `123456`
- Penalises passwords with too many repeated characters
- Generates random passwords using Python's `secrets` module, which is
  designed for security
- Choose the length and which character types to include (lowercase,
  uppercase, numbers, symbols)
- Option to exclude confusing characters such as `l`, `1`, `I`, `O` and `0`
- Every generated password contains at least one character of each type chosen

## Example
    --- PASSWORD TOOL ---
    1 Check strength  2 Generate password  3 Quit
    Choice: 1
    Password to check: abc
    Score: 22/100 - Very Weak
      - Use at least 8 characters (12+ is better).
      - Add uppercase letters.
      - Add numbers.
      - Add symbols.

    Choice: 2
    Length (e.g. 16): 14
    Lowercase? [y/n]: y
    Uppercase? [y/n]: y
    Numbers? [y/n]: y
    Symbols? [y/n]: y
    Exclude confusing characters (l, 1, I, O, 0)? [y/n]: y
    Generated: k7#Xv@Rp4M!tZc
    Strength: 100/100 - Very Strong

## How the score works
- **Length:** 3 points per character, up to 16 characters (maximum 48)
- **Variety:** 13 points each for lowercase, uppercase, numbers and symbols
  (maximum 52)
- **Penalties:** common passwords are capped at 10, and heavy repetition
  loses 15 points
- The score is kept between 0 and 100

## Reflection

**What I built:** A tool with two parts. The checker scores a password on its
length and the types of characters it uses, and gives tips to improve it. The
generator builds a random password from the length and character types the user
picks. It brings together strings, loops, randomness and functions from the
earlier tasks. For the level-up, I added the numerical score and the option to
exclude confusing characters.

**What broke:** At first the generator sometimes left out a character type. For
example, I asked for numbers and symbols, but a password came out with none of
them, because every character was picked completely at random. I fixed it by
choosing one character from each selected type first, then filling the rest
randomly and shuffling the result. Excluding confusing characters also needed
care, because it had to be applied to each pool before picking.

**What I'd change:** The score only looks at length and character types, so a
predictable password like `Password1!` still scores as strong. I'd check
against a much bigger list of common passwords and detect patterns like
`1234` or keyboard runs like `qwerty`. I'd also let users generate several
passwords at once and add tests for the scoring and generating functions.
