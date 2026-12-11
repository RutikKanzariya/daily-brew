# AI notes

> Draft. These problems happened while Claude was building this, and were found by its own testing,
> not by me. Before submitting: reproduce each one, rewrite in your own words, and say honestly who
> caught it. Better still, replace them with ones you find while grading the real answers.

## Where the AI got something wrong

1. **Order-status shortcut was too greedy.** "Where is my coffee sourced from?" and "Is my order
   eligible for free shipping if it is still under 499?" both got the "share your order number" reply.
   Found by trying wordings that were not in the test set. Fix: "my coffee" now counts only with a
   "not arrived" phrase, and "still" alone no longer counts. Covered by tests.
2. **Questions about children were not treated as medical.** "Can kids drink this?" went down the
   simple route to the small model without the safety entry. Found the same way. Fix: added child
   words to the medical pattern.
3. **No date in the prompt.** The KB has an offer with start and end dates, and customers ask "is there
   a discount right now?", but the model was not told today's date. Found while reviewing the prompt.
   Fix: the improved version adds the date. The baseline is left as given.

4. **The first prompt passed the code tests but gave misleading answers.** With the real model it offered
   to check a pin code and find the "nearest store", and said an offer was valid "from today" (it began on
   1 December; adding today's date to the prompt probably caused this). Found by reading all the real
   answers against `eval/expected.md`: it scored 11/15 against the baseline's 12/15. Fix: four extra
   prompt rules, then 13/15. This is a good one to show in the video.

## A decision I made against the AI's suggestion

_TODO (yours). Write a real one. Things worth questioning: Should Hinglish really go to the big model?
Should medical questions skip the LLM and use a fixed reply? Is the 80-word limit too tight?_