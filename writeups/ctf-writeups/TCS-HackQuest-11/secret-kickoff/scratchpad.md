# Secret Kickoff — scratchpad

Target: http://challenge.tcshackquest.com:39665/
Artifact: secret-kickoff.mbox (expires in 30 min; re-download if needed)
Answer: meeting location, spaces optional.

## Artifact ciphertext (mail 3)

0.577 0.231 1.000 0.192 0.154 0.462 0.346 0.038
0.077 0.423 0.731 0.462 0.346 1.000 0.923 0.423
0.231 1.000 0.500 0.077 0.423 0.231 0.423 0.615
0.692 0.346 0.923

## Observation 1 — denominator 26

Every value is k/26 rounded to 3 decimals:

0.577=15/26, 0.231=6/26, 1.000=26/26, 0.192=5/26,
0.154=4/26, 0.462=12/26, 0.346=9/26, 0.038=1/26,
0.077=2/26, 0.423=11/26, 0.731=19/26, 0.923=24/26,
0.500=13/26, 0.615=16/26, 0.692=18/26.

So multiply by 26 and round -> integers 1..26 (A1Z26).

Integer vector:
15 6 26 5 4 12 9 1 2 11 19 12 9 26 24 11 6 26 13 2 11 6 11 16 18 9 24

A1Z26 (1=A):
A F Z E D L I A B K S L I Z X K F Z M B K F K P R I X
=> AFZEDLIABKSLIZXKFZMBKFKPRIX

That is not a location by itself. Need the custom cipher layer.

## Status / next hypotheses

- [ ] Vigenere over the 1..26 vector with football/secret-themed keys
- [ ] Affine cipher brute force
- [ ] Hill cipher (27 = 9 blocks of 3; key maybe 3x3 from a word)
- [ ] Transposition after letter mapping
- [ ] The "fractions" are exact k/26, so the cipher probably works on 1..26 and the decimals are just the normalized output.

## Dead ends

(none yet)
