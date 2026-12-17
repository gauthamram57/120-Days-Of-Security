# Secret Kickoff — TCS HackQuest (100 pts)

> The numbers seem small, but perhaps they were never meant to stay that way. Give them the breadth of an entire alphabet and watch where they land. Some may fall awkwardly between places, but cryptographers rarely have much use for fractions when letters are waiting.

**Flag:** `HQ11{d0f5293a0fef174d0aedc4bf65c72643}`

![The challenge](screenshots/01-challenge.png)

---

## 1. The app

`http://challenge.tcshackquest.com:39665/` is a small cryptography challenge
app. Register an account, log in, and download the per-account artifact:

```text
secret-kickoff.mbox
```

The mailbox contains a short conversation between Aarav and Vivaan. The last
mail is the ciphertext:

```text
0.115 0.731 0.385 0.308 0.346 0.808 0.308 0.731
0.231 1.000 0.077 0.500 0.654 0.385 0.577 0.231
0.308 0.615 0.731 0.308 0.231
```

There are 21 values, all between 0 and 1.

## 2. The custom cipher

The hint says to give the numbers “the breadth of an entire alphabet” and that
“cryptographers rarely have much use for fractions when letters are waiting.”
The values are exact multiples of **1/26**, rounded to three decimals:

```text
0.115  ~  3/26
0.731  ~ 19/26
0.385  ~ 10/26
0.308  ~  8/26
0.346  ~  9/26
0.808  ~ 21/26
...
1.000  = 26/26
```

Multiply each value by 26 and round to the nearest integer:

```text
3 19 10 8 9 21 8 19 6 26 2 13 17 10 15 6 8 16 19 8 6
```

Map `1..26` to `A..Z`:

```text
C S J H I U H S F Z B M Q J O F H P S H F
```

The custom cipher then shifts every letter back by one position:

```text
B R I G H T G R E Y A L P I N E G O R G E
```

The recovered meeting location is:

```text
BRIGHT GREY ALPINE GORGE
```

The Caesar shift is **per-artifact**. The earlier player artifact in this
folder (`artifact.mbox`, account `gt_sk_1796457283`) uses a `+3` shift and
decodes to:

```text
DICH GOLDEN VOLCANIC PENINSULA
```

So the general recipe is: map the fractions to A1Z26, then try the 26 Caesar
shifts and keep the one that reads as a location.

## 3. The flag

Submit the location on the app (spaces optional). The app confirms the answer
and displays the flag:

![Correct answer](screenshots/02-correct-answer.png)

The app **re-issues a new flag on every correct submission**, and the flag has
a short validity window. The accepted flag was generated fresh and submitted
to the HackQuest platform immediately:

![Platform accepted](screenshots/03-platform-valid.png)

```text
HQ11{d0f5293a0fef174d0aedc4bf65c72643}
```

## 4. Why it works

- The decimal values are just alphabet fractions with the denominator 26.
- Dropping the fractional part after multiplying by 26 gives letter positions.
- The custom cipher applies a one-letter Caesar shift; undoing it yields the
  plaintext location.

## Quick reference

```bash
cd "TCS HACQUEST/Secret Kickoff"
python3 solve_kickoff.py
# recovered location: BRIGHTGREYALPINEGORGE
```

The script parses the mbox, converts the fractions to letters, and prints the
location. The app re-issues the flag, so the accepted value is stored in
`flag.txt`.

**Flag:** `HQ11{d0f5293a0fef174d0aedc4bf65c72643}`
