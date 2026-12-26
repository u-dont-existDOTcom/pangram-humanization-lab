# Why whole texts fail: small traces add up (26 December 2026, 01:44 to 02:03 UTC)

Joel rewrote the two paragraphs he was given and checked them himself: [meetings](https://www.pangram.com/history/8a8b8585-5196-47ee-a0f3-ece0f24d382e), [Porto](https://www.pangram.com/history/4ec44f2c-b56c-4332-a862-952d1ce5f869), both Human, High. He added a third version of Porto that reads [AI, mostly High](https://www.pangram.com/history/abb68741-e8e2-4dee-a51a-cf18c36529c2), "which shows you how sensitive pangram is". He also lifted the limit on the OpenAI key: "you can spend as much as you need on the openai key i'm not using it otherwise".

All checks: Pangram 4.2, web app, one each.

## One sentence can turn 125 words

The Human and the AI version of Porto differ in the first sentence only: "It's lunchtime and you're in Porto, so why not take a breezy stroll down the hill to Ribeira, the picturesque riverside district?" against "When it's lunchtime in Porto, go ahead and take a stroll down the hill to Ribeira, the picturesque riverside district."

| Joel's Porto paragraph | Result |
|---|---|
| without a first sentence | [Human, High](https://www.pangram.com/history/f555ee32-8d09-4a12-bec4-8a1bac2e5419) |
| his first sentence as a statement ("so take a breezy stroll") | [Human](https://www.pangram.com/history/07300ba2-834a-46a4-aecd-1d3e42974056) |
| his first sentence without "breezy" | [Human](https://www.pangram.com/history/c641a4e5-e2fb-4a5a-a807-bda9560749a9) |
| the AI version's first sentence as a question | [Human, partly Low](https://www.pangram.com/history/b93ccd31-b49a-439a-80cc-0bd87593e390) |
| ChatGPT's first sentence in front | [100% AI](https://www.pangram.com/history/04a65bec-94c3-4710-a74e-3ae796c3459c) |
| ChatGPT's first sentence at the end | [Human, High](https://www.pangram.com/history/837ba309-0bc8-4412-962a-3e46b992487b) |
| one ChatGPT sentence in the middle | [Human](https://www.pangram.com/history/d136ab6e-8889-4129-a858-09cca6b87a08) |
| ChatGPT's last sentence | [100% AI](https://www.pangram.com/history/29bbd930-9ba3-437b-a558-38c1bf93aeb0) |
| his first sentence, the rest ChatGPT's | [100% AI](https://www.pangram.com/history/4216924c-d5e4-41bb-871a-31a3ff570efb) |

Meetings: ChatGPT's first sentence and the rest his: [Human](https://www.pangram.com/history/7231694a-0384-420e-93a7-b55ca8436fa4). His first sentence and the rest ChatGPT's: [100% AI](https://www.pangram.com/history/af488656-1f35-4df7-a970-731904938d63).

So the whole text is judged at once, and a text near the edge turns on one sentence. Which sentence does it isn't simply a matter of place.

## The longer the text, the fewer pass

Variant A on N1 to N4, the same rewrites checked in three ways:

| Checked as | Human |
|---|---|
| single paragraphs of 50 words and more | 16 of 29 |
| two paragraphs together | 5 of 15 |
| whole texts | 0 of 4 |

**Paragraphs that pass alone fail together.** The six of N1 that pass alone, joined: [100% AI, High](https://www.pangram.com/history/025b70d5-3431-4139-a99d-7118fdda323b). The five of N2: [100% AI](https://www.pangram.com/history/41457bb7-e43b-45af-a511-d3fcc4ff2bbb). N1 without its one failing paragraph: [100% AI](https://www.pangram.com/history/57a91d93-69de-4367-8fc6-dd59551405d2). So it isn't one bad paragraph that spoils the rest, and choosing passing paragraphs can't work. Each paragraph keeps a little of ChatGPT, too little to be called in 70 words and plenty in 450.

**Correction.** On 25 December Joel was told that variant A failed on the two paragraphs he was given. It had only been checked on them joined to the next paragraph. By themselves its versions pass: [Porto](https://www.pangram.com/history/0f14e781-9bbd-4339-8774-8ccc74fc1679), [meetings](https://www.pangram.com/history/153fca0c-1a4a-4a63-abe1-214ce5eb43e0).

## What Joel does with the meetings paragraph (every point kept, nothing added)

Four sentences become three. "An hour-long meeting involving six employees consumes six hours of collective working time. That calculation does not even account for preparation, interruptions or the effort required to regain concentration" becomes one sentence that runs on: "will take up 6 hours of staff time, before even accounting for time spent preparing for the meeting, being interrupted by it, and getting back their concentration afterwards". Things get their owner: "their concentration", "interrupted by it", "if those people are doing jobs which require", "a useful day for them". Variant A keeps ChatGPT's four sentences one for one.

His Porto version adds some things that weren't there (the street performers are what most people notice first, "unique local culture", "almost any one of those eateries", "do as the locals"), so it is no model for keeping facts.

## Making the AI side of the pairs more polished doesn't do it

Ten new AI sides, written by GPT-6 Luna from a person's text under six different requests (article, answer, blog, improve my draft, essay, column): 5 AI Assisted, 3 AI Detected, 2 Human. None reads as ChatGPT's own texts do. The plan of 25 December (more pairs of that kind) is dropped after $0.18.

## What follows

The rewriter has to leave less in every sentence, and what it leaves only shows over a whole text. So: a detector of our own, trained on people's texts against ChatGPT's and against our own rewriter's, reading whole texts; then rounds in which the rewriter is moved towards those of its own rewrites that this detector finds more like a person's and that say what the source says. No Pangram reading is used in any of it; Pangram only tests the result. Scripts in this folder.
