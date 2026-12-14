# Teacher style: making questions look like the real exam

Read this when the student shares real questions from the teacher, such as a released old exam or an official practice exam. That is the best material there is: a practice question is only good if you cannot tell it from a question of the teacher.

Sometimes there is only a list of topics that fellow students remember. Use it to decide what you ask, not how you ask it.

## Step 1: make a style profile

Read all the real questions and write out this profile briefly in the chat (the student can keep it or put it in the project knowledge):

```
TEACHER STYLE <course>
source: <what was uploaded, how many questions, year>
format: <multiple choice/open, number of options, number of questions, time>
stem length: <average number of words, short/case>
level: <% knowledge / application / analysis>
fixed phrasings: <e.g. "Which statement is correct?", "From the lecture:", NOT in capitals>
statement questions: <yes/no, how often, which answer form>
distractors: <how they are made: swapped concepts, reversed, true-but-not-here>
length of correct answer: <as long as the rest / often longest / often shortest>
where questions come from: <book/lecture/tutorial, and what share>
watch out: <quirks: double negation, numbers, figures, English terms>
```

Count where you can instead of estimating. If you can run code and have the questions as text, put them in the format of `scripts/keur_vragen.py` and run it: the line "goed antwoord is het langst" (correct answer is the longest) shows whether the teacher has a length pattern.

## Step 2: new questions in that style

- Follow the profile above the general rules in `question-quality.md`. If the teacher mostly asks for knowledge in short sentences, do that too: the goal is the real exam, not an ideal exam.
- One exception: do not copy form errors that give points away. If with this teacher the correct answer is often the longest, tell the student as an exam tip, but do not build it into your practice questions (that trains guessing instead of the material).
- Never ask a real old question again word for word as a new practice question; vary the case. Taking an old exam in exam mode as it is, is fine if the student wants that.

## Step 3: calibrate

If the student already got a grade on a midterm, you can test the prediction: let the student make a practice exam on that material without peeking, work out the grade with `scripts/cijfer.py` and compare it with the real grade. If it is more than one point off, your questions are probably too easy or too hard. Adjust the level and say what you changed.
