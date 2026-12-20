---
title: Encryption program
summary: Caesar and substitution ciphers with `str.maketrans`, case preserved and punctuation untouched, plus a little menu to use them.
runtime: browser
skills: [string methods, indexing, str.maketrans/translate, ord/chr, input loops]
---

## Goal

Encrypt and decrypt messages with two classic ciphers. They aren't secure, but they're a great workout for strings.

## Requirements

1. `caesar(text, shift)` moves every letter `shift` places along the alphabet, wrapping around (`z` + 1 → `a`):
   - Case is preserved and non-letters are unchanged: `caesar("Hello, World!", 3)` → `"Khoor, Zruog!"`.
   - A negative shift decrypts, and any int works (`shift=29` is the same as `3`).
2. `make_key(seed)` returns a 26-letter string, a shuffled copy of `"abcdefghijklmnopqrstuvwxyz"`, using `random.Random(seed)` so the same seed always gives the same key.
3. `substitute(text, key)` replaces `a` with `key[0]`, `b` with `key[1]` and so on, keeping case: if `key` starts with `"q"`, then `"Ab"` → `"Q?"`. Use `str.maketrans` + `translate`.
4. `unsubstitute(text, key)` reverses `substitute`.
5. `main()` asks `"(e)ncrypt or (d)ecrypt? "`, then `"Text: "`, then `"Shift: "`, and prints `Result: <text>` using `caesar` (decrypt = negative shift). For any answer other than `e` or `d` (case-insensitive), it prints `Please type e or d.` and asks again.

## Example session

```text
(e)ncrypt or (d)ecrypt? x
Please type e or d.
(e)ncrypt or (d)ecrypt? E
Text: Attack at dawn!
Shift: 13
Result: Nggnpx ng qnja!
```

## Stretch goals

- Add the substitution cipher to the menu, with the key printed so it can be shared.
- Brute-force a Caesar message: print all 26 shifts and spot the readable one.
- Frequency analysis: the most common letter in English text is usually `e`.
