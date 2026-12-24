# My view on clean code: *a title of your own*

<!--
The template for your report in Assignment 3: copy it to report.md in the root of your repo and write there, never
in this file. Keep the headings. Replace each comment with your text.

You write the report as you go: most exercises end with a step "Your findings on ..." that tells you which chapter
to add a few lines to. Bullets are fine while you work; rewrite them into prose before you hand in.

Every claim about your own work needs evidence that only you have: a commit (its SHA, linked), a line of code, a
number you measured, a mistake you made. A general definition without an example of your own does not count.

doc/writing-the-report.md explains what each part should contain, and how it is graded.
-->

- **Name:** *David Charlier*
- **Email:** *david.charlier0016@stud.hkr.se*
- **Education program:** *Software Development TBSE3*
- **Group in Assignment 2:** *Group 42, [repository](https://github.com/CatDruid/SPAssignment2)*
- **Video:** *link to your video, 5 to 7 minutes*

## 1 What I think clean code is, version 1

I think the definition of clean code can be seperated based on the factors that make it up:

Readability:
For readability I think the most important aspect is that each function and class has one purpose which can be inferred from the name; This outlines a clear structure that makes it easy to follow. On a smaller scope formatting plays a huge role. For example, after declaring the variables at the start of the method, leave two lines of space until the 'real' execution starts and then more space when a value is returned or the final line is executed. This creates visual seperations between the steps of the method. Also, I think it is important to differantaite between 'elegant' and readable code; Even though a one-liner may look cooler, does not mean it is more readable.

Testing:
The main difference between easy to test and hard to test code is the structure. When you keep each method or class focused on one thing, it makes it easier to outline the behaviours to test for and narrows down the number of edge-cases per test subject. Predictable outcomes are also a must to some extent to assert the correctnes of the output. This, for example, is done nicely in `dice.py`, where you can pass a fixed rng to the dice to test for the correct result.

Future changes
Compartmentalization is very important to make future changes more easy. For example, a codebase, where the frontend is completely seperated from the business logic in the backend, makes it easy to change from a website to an app. Having parts not rely on the others and be indepentend is key to this. This describes the standard of `low coupling and high cohesion`. Also, the other two factors, readability and testability, play a huge role in making future changes easier.

<!--
Replace this comment with one to three paragraphs: what makes code easy or hard to read, test and change, in your
own words, from the code you have met so far.

Written at the end of exercise 03, before the course has said much about clean code, and committed then. Do not
change the text afterwards: chapter 11 compares with it, and the commit shows when it was written.
-->

## 2 The project and its tools

<!--
How a Python project is set up in the course, and the tools that keep it in order: uv, poe, ruff, pytest, coverage.
Which helped you, which got in your way, and which would you keep in your next project?
-->

- uv is new; though new other project managers like git or node.js
- poe is new; I like it, its nice to have preset commands to run certain things for checks etc
- ruff new idk what it does for now tbh; gives you the option for quick fixes ?
- Tests I knew but not to the extent of coverage or the complexities
- md I know but had to fresh up on syntax; mermaid graphs are new

### What I did

### An open question

### What I think now

## 3 Unit tests

<!-- Writing tests: what to test, arrange-act-assert, fixtures, parametrize, coverage and what it does not show. -->

### What I did

- create unit testing methods
- used pytest.mark and pytes.fixture
- achieved 100% coverage through all the tests
- just because every line was run does not mean there is not unexpected / unwanted behavior
- the lines are covered in seperate iterations i.e, different context determines if behavior is correct
- 100% coverage only checks basic code and edge-cases; high-coverage still better tho
- could test for negative numbers on the dice; goal is infinite
([`6e820ea`](https://github.com/Nerfier/MSP-exercises/commit/6e820eadc035b919087ee68b65da9da9be0b8fb7))

### An open question
How do you handle tests for large programs; This small game already took so many tests and doesn't even cover everything. How do you know what you should test for best efficiency?

### What I think now

## 4 TDD

<!-- Test-driven development: red, green, refactor, and what it did to your code and the way you worked. -->

### What I did

- Created a computer for the pig game from scratch
- implemented it using TDD: 
=>
    - Red: Write test that will fail
    - Green: Implement the least amount of code to make it work
    - Refactor: refactor the code if needed
    - Repeat
- Was good to implement the wants_to_roll() method
    - Each new test dictated logic that I had to implement to make it work
    - end refactor cleaned up the code to be more readable

Thougths
- Good for step by step implementation and can healp make it easier to create logic
- Red, green, refactor keeps the code base clean and dictates robust workflow to follow -> better for group projects ?
- TDD sacrificices a lot of time to commiting and each step, i.e. there is a lot of overhead for every implementation
    - Does not feel worth it for some things, e.g. the play_turn method
    - Could have written that in 20 seconds with the requirements
- Its said that a plus is having clear requirements already and go by there step by step; But I can also do that if I use the requirements withought the three step structure;
- The requirements needed before are a good habit it enforces
- But it is just too slow I think; better to implement based on the requirements and then test for edge-cases or behavior in general

([`0f084c6`](https://github.com/Nerfier/MSP-exercises/commit/0f084c6673ed385c4443d86ab5a28bfbf2709594))

*Where did the tests decide the design: the names, the parameters, the split into `HoldAt` and `play_turn?`*
- Its not the tests themselves that dictated the structure but the predetermined reqs.
--
- The steps weren't too large; If that was the case just break it up into smaller steps
*Comparison to code first*
- I like code a lot more because writing all the tests and then commiting when you know it fails feels slugish and unnesseccary
- The structure it imposes on the code is good and it guarantees behaviour that you expect and want
- Still not worth it though imho

### An open question

Is there a compromise method where you do a test first approach but decrease the overhead time needed to commit etc.; Maybe first write down a list of reqs.: and try to follow that step by step; Though that is kind off the same thing as TDD without commiting each time.

### What I think now

## 5 Code that is hard to test

<!--
Code that was not written to be tested: what made it hard (input, output, randomness, time, globals),
characterisation tests, seams, test doubles and monkeypatch.
-->

### What I did

- Made characterization tests; CHeck what exisiting code does, not what it should do; For you to grasp the behaviour
- Used monkeypatch: `sys.stdin` => `str[]`; Can replace snippets inside the code to make it easier to test, e.g. `radom.randint` => `lambda a, b: 5`
- Get 100% coverage using characterization tests to ensure behaviiour and for checking later when refactoring
- Add seams to make an point where you can test
  - extract methods to test unit behaviour
  - use paramters with default values to dependency inject user input
  - inject fake dice with deterministic behaviour
- From that you can build unit tests and refactor while ensuring behaviour stays the same but testability improves

Which of the things that made the code hard to test was the hardest to get around, and which seam solved it?
=>hardest was to imitiate user inputs; fixed first using monkeypatch, then using dependency injection

Which characterisation tests would you keep now that the unit tests exist, and which would you delete? Why?
=> Characterization tests are for understanding the code, so now that I understood it, technically they could all be migrated to unit tests; Though I probably would like to keep the core behavioru checks and maybe input sanitation checks ?

When is monkeypatch the right tool, and when is it a sign that the code should change?
=> Its probably a good sign to change the code when you use monkeypatch too much or the method seems to get too convoluted; Though this can also go the other way, i.e. having great testability, but achieving that by using 5 dependency injections into one method can really decrease readibilty; So a good middle should probably be good. 
Dependency injection that is used a lot should be kept, but for things that you just quickly need to check / change; A monkeypatch is a good idea.

([`c8ab461`](https://github.com/Nerfier/MSP-exercises/commit/c8ab461e3a502ac10c3bc48e6367bd1c5f483257))

### An open question

Should characterization tests be kept afterwards or should they be migrated into unit tests? Because I now understand the code but they could be kept for others or myself in the future I guess? Because they could be migrated to unit tests.

### What I think now

## 6 Clean code

<!-- Names, functions, structure, smells and refactorings: the code you made cleaner, and the rules you broke. -->

### What I did
- Search through code for smells
- Found a lot of mysterious names and magic numbers
- Also long function and conditionals
- Refactored smells step by step
  - First renaming; Then magic numbers extraction
  - code duplicates into function
  - then conditional into map lookup
  - extracted methods out of long receipt()
  - split receipt() into calc and format part
- Also did not change primitive obsession smell, i.e the order being a list of strings, because too much work -> change tests, business logic etc.

- Renaming the variables and unpacking the tuples was the best step for readability; The rest also helped but having cryptic names is the greates hindrance
- Smallest difference was made by changing repeated conditionals into dict lookup in terms of readability

- Had a few steps go red
  - When renaming `t` => `total` and `subtotal` because of splitting into two variables there were some overlooks
- Also when splitting receipt() into calculation and formatting; forgot to make if statements for delivery and discount also during formatting; As it shouldn't be added if there are none
- I did undo at first when I didn't know what causes the bugs, then implemented step by step while checking for tests; Then when it failed I debugged

- I added one test because I thpought it wasn't covered but now I am not sure anymore; it was the for `pizza_price()`, where the size factor wasn't necessarily checked. 



- Which refactoring made the biggest difference to how easy the code is to read? Which made the smallest?
- Did a step ever go red? What had you missed, and did you undo or debug?
- Where did the tests not protect you, and how did you notice?

([`aa45ce2`](https://github.com/Nerfier/MSP-exercises/commit/aa45ce2d1cbc231870c6e68d19f50ed78d8d0405))

### An open question

Even though I believe it is now more readable, testable and better structured, I think I added, relatively seen, a lot of code; There should be a threshold where having a program so small or uncommonly used that it is not worth the effort to refactor all the smells ?

### What I think now

## 7 Metrics

<!-- The numbers from ruff, radon, complexipy and coverage: what they showed, and what they did not. -->

### What I did
- Gathered the metrics for the before and after of the pizzeria refactor
- Put these values side by side and evaluated the change
- E.g. cyclomatic complexity went down, especially average because of more functions
- Figured which numbers changed why; Number of lines increased, as well as maintainability index
- Saw what the metrics cover and what not 
- => Godhart's law, if the metrics become the goal the true goal is lost, i.e. it is easy to get good numbers while the code is still bad
- The last call / judgement is up to the developer
- But the numbers can indicate problems, e.g. start with a function with a high cyclomatic complexity



**Which number surprised you most, and what explained it?**
That the cyclomatic complexity of receipt only went down by two (11 - 9). This was because it still did a lot, just  in a more refined and readable manner.
**Which change in 07 made the code better without moving any number?**
Renaming the variable names did certainly the most in terms of readability, but this is not tracked by any metric
**Would you trust a colleague who said "I refactored the code, and the maintainability index went up by 10"? What would you ask?**
Ît does tell me mostly that probably the line count went up and comments were removed or the refactor was unsuccesfull. I would ask them two show me a comparison of the code, or a snippet if it is a lot.

### An open question

Are there other relevant metrics that may be worth tracking which have not been mentioned. It would be nice to track readability improvements such as renaming, though that may provoke Godharts's law. AI is probably good at measuring something like this? 

### What I think now

## 8 Teamwork in Assignment 2

<!--
What you saw of your own and your group's work: what was hard or a challenge, in the code and between you, and a
part of your own work you are pleased with. From your diary and the group's history.
-->

## 9 My own refactoring

<!--
A small refactoring of your own, in this repo: the code before, the tests you put around it first, the steps, and
the code after, measured before and after. Link the commits, and the tags before and after.
-->

### First Notes:

Bugs:
- if not a valid category; it will fail, (Also capitalization) because no safeguard, i.e. questions is None
- pressing enter to answer takes the first option
- You can choose an option that is removed by the joker
- Maybe: For each three in a streak it doubles, but four in a row doesnt ?

**Hard to test**
- input()
- print()
- random(); A lot, shuffle questions, answers, joker
- time() to get measure time
- 5 global variables
- load() from .json
- highscores from .json

**Smells**
- Mysterious name [hs, s, cat, t, x, o, q, p, a, qs, pct, e] (everywhere)
- Magic numbers [5 in 38, 40 in 46, p values in 70 and 72], more in scoring
- Duplicates [print("=")]
- Long function [ask: print questions, use joker, get answer, record points, print out]
- [play: load, get name, print categories, keep time, print, end screen, highscores]
- Comments [Not really helpful]
- Repeated contitionals [line 67: kinda weird, line 111 for pct]
- Primitive obsession [Nothing concrete for now]
- Old code (128)

Metrics before
- Complexity matches observations; Play() and ask() are the 
  main problems

### What I did

- Played the game to get familiar witht the behaviour
- Tested edge cases while playing
- looked at the code
- Identified points, which make it hard to test
- found smells
- looked at metrics
- Created first characterisation test using monkeypatch

**Which bugs did you find by playing, and which by reading the code?**
Looking at code: Invalid category results in error
Playing: You can choose an option eliminated by the joker

**Which of the stand-ins in the harness would not be needed if the code had been written with tests from the start?**
the random and user inputs

**Which smell will you start with, and why that one?**
Definitely the mysterious names, it is easy to start with and helps greatly during later refactors and understanding the code in generall

([`0307728`](https://github.com/Nerfier/MSP-exercises/commit/030772867caab4e9853a9cb42d9ba35a48df017c))

### An open question

Is it that easy to write code like this? It feels like even if it is made in a rush, it should have some structure, though I gues that depends on the level of the programmer.

## 10 The whole quiz

<!--
For grade 4 and 5: the rest of the quiz after chapter 9, under test and refactored, both bugs fixed test first,
measured before and after. If you aim for grade 3, write "Not done." here.
-->

## 11 What I think clean code is, version 2

<!--
Written last. What you think clean code is now, set next to version 1: what changed, what did not, and why. Point to
the chapters that changed your mind.
-->

## 12 References

<!-- The sources you refer to in the text: at least one from the course and one from outside it. -->
