---
title: Madlibs
summary: Ask for a few words, then drop them into a story. Practises input, cleaning text and f-strings.
runtime: browser
skills: [input, f-strings, string methods, functions]
---

## Goal

Build a word game: the program asks the player for some words *without* showing the story, then prints the story with their words in it.

## Requirements

1. `build_story(adjective, noun, verb, place)` **returns** this exact text, with each word cleaned (stripped and lowercased):

   ```text
   Today I went to a very ADJ place called PLACE.
   I saw a NOUN that started to VERB right in front of me!
   It was the most ADJ day ever.
   ```

   `PLACE` is the only word that should be Title Cased (it's a name).
2. `main()` asks for the four words with these prompts, in order: `"Adjective: "`, `"Noun: "`, `"Verb: "`, `"Place: "`. Then it prints a blank line followed by the story.
3. Keep all `input()`/`print()` calls in `main()`. `build_story` must not print.

## Example session

```text
Adjective: Fluffy
Noun:  dragon
Verb: dance
Place: tiny town

Today I went to a very fluffy place called Tiny Town.
I saw a dragon that started to dance right in front of me!
It was the most fluffy day ever.
```

## Stretch goals

- Pick one of three story templates at random (`random.choice`, see M5).
- Refuse empty answers and ask again (`while` loop, see M2).
- Let the story template live in a `.txt` file with `{placeholders}` and use `str.format(**words)`.
