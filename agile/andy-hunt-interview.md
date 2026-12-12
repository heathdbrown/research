---
type: note
summary: Andy Hunt on Scrum, principles turned dogma, mindful learning, LLMs as autocomplete, and users versus engagement — from a Book Overflow interview.
tags: [agile, scrum, llm, craft, pragmatic-programmer]
updated: 2026-12-12
---

# Andy Hunt Interview — Craft, Agile, and LLMs

Book Overflow interview with Andy Hunt, co-author of *The Pragmatic Programmer* and signatory of the Agile Manifesto, recorded shortly before Thanksgiving 2026. Quotes below are verbatim from the [auto-generated transcript](andy-hunt-interview-transcript.txt) and cited by video timestamp.

## Key Points

### Agile, Scrum, and principles turned dogma

- Scrum is his blunt example of an industry practice that should be dropped: "scrum's horrible. Like if you're doing scrum, don't." (11:09) and "You're shooting yourself. Just just just don't." (11:17).
- The industry's habit is inverted: "We embrace the things that we know don't work and go whole hog" (11:34) — doing the same thing harder is not a fix.
- His durable books are the ones about people, not frameworks. Quoting Jerry Weinberg: "Every problem is a people problem at the end of the day." (12:06) The reason *The Pragmatic Programmer* lasted is that it avoided "particulars of the languages and the frameworks and the environments at the time" (9:46) and asked "what's always always going to be the case?" (9:54).
- For mission-critical work he endorses "slow and boring technology" (13:09): "We don't want flashy. We don't want the latest point release of whatever." (13:20)
- Principles become dogma when applied without intent. A client took "configuration in a separate out outboard config file was better than hard coding it in the code" (40:12) to tens of thousands of variables and "just blew their feet right off" (41:46). Likewise, "People think that don't repeat yourself means never copy code and it's not that simple." (41:54): code serving different purposes should be copied, rather than bent into functions with "eight boolean variables" (42:16).

### LLMs: autocomplete, not a thinking partner

- "It's not even close to AI" (18:58) — these are "generative LLM or slot machines or whatever you want to call it" (19:05), effectively "a giant giant copy and paste autocomplete" (19:13). He compares this to the older habit of finding a snippet and pasting it from Stack Overflow or a search engine.
- Reported productivity gains are not proof the tools are smart: "What it says is the expressive power of our programming languages sucks." (19:59). Common boilerplate "should be a line in a framework" (20:25) or handled by a compiler.
- The boundary he draws: "If you consider it to be an assistive copy and paste generator, hey, more power to you." (22:05), but "The minute you let it think for you, though, now you're screwed." (22:23). He uses it for bounded syntax questions ("How do you do this in in Rust?" 44:01) but says of "Write me an app that does this. Hey, look, it seems to work." (44:18): "That's crossing a line." (44:25)
- Programming in prompts repeats an old mistake — "program code in AI using plain English, which is like the worst possible modality to try to program in" (47:47). The joke version: a request for "a concise and deterministic description of what my program is doing" resolves to the code itself (48:15).
- His test for generated work: "If you don't know how it works, how are you going to fix it when it breaks?" (43:12) He concedes the replacement-and-repair counterpoint — nobody darns socks or repairs toasters now (45:22–45:37) — but reports products that "seems to work dynamite until it doesn't and then what" (44:50).

### Learning, curiosity, and determinism

- "the two most important things a programmer does is learn and communicate." (22:40) — learning the system, the team, and what users "say they want, which ain't what they really need" (23:00). His concern is that AI "strips all of that" (23:22), leaving people unable to "construct a basic sentence anymore without the computer's help" (23:57).
- "the secret to learning is insatiable curiosity." (25:37): ask how the model produced a result, what the training data and weights were, and what a different or local model would do.
- The underlying value is "mindfulness and this idea that you need to be deliberate in how you're acting and and how you're learning" (24:06); he worries the need for it "has only increased" (25:11) in an LLM age.
- He proposes "meanantime to determinism" (49:10) — on the model of mean time to recovery — for how long it takes to get from a prompt to "output that I can own and grok" (49:20), and points to the whiteboard test: "you should always pass the whiteboard test" (49:36). Both are his proposals, not established practice.
- On whether this moment is truly different: "Yes and no and maybe." (18:10) He notes that techniques from early computing "wouldn't work or would actually work against you on today's equipment" (27:27), while "they still haven't replaced programmers. And of course they never will. You know, our tools will change, our methods will change" (21:57).

### Users versus engagement

- The craft's premise was "making your users lives better" (28:18), echoed in Kathy Sierra's notion that "your job as a developer is to make the users awesome" (28:27). His complaint: "It's not about making the users anything except addicted." (28:43)
- The modern focus is "how can we get the number go up for the stock price" (32:36) and engagement; he traces his own awakening to *The Age of Surveillance Capitalism* (33:28) and calls short-form content "the crack cocaine version of of attention farming" (33:36).
- Software's real subject is "problem solving" (53:55): "We're trying to solve problems and we happen to use software to do it." (54:04) He warns that many people can issue "AI please do thing" (55:42) without the decomposition muscle to see that "this could be a script" (55:42).

### Craft and career

- The blunt career advice: "If you don't love what you're doing, why are you doing it?" (1:01:59), followed by "you should not waste our precious hours doing something nasty for some surveillance capitalism company" (1:02:40). His closing framing to younger listeners is to persevere rather than panic at a changing field (1:00:49–1:01:42).
- Recommended reading is about creative process rather than technology — books on creativity, artists, and musicians at work (58:20–59:33) — plus his novel *Wastrel Hall* (59:42).

## Where It Stops

- This is a conversation, not a position paper. "Scrum's horrible" (11:09) is an opinion delivered with laughter; he does not build a case for it here, and he names PRs for internal teams as "a separate problem" (11:24).
- His stance on LLMs is conditional, not abolitionist: assistive use is "fine" (22:05), bounded generation of SQL or syntax is fine (43:53–44:18), and he says "no, you don't have to write every line by hand" (32:07).
- He flags his own uncertainty repeatedly — book dates are "a little fuzzy" (2:49), the config-variable counts are guessed (40:36), and the date the internet became commercial would need a lookup (35:49).
- On the "fix it or replace it" question he genuinely does not land: "I don't know. Maybe that sounds kind of..." (45:13).

## Claims to Verify

These lean on outside facts and are recorded, not endorsed:

- An ad in *Byte* magazine "probably around 1978 or so" claiming programmers would be unnecessary (21:16–21:24); he says "half a century agoish" (21:53).
- Fred Brooks attending one of his lectures and praising the book (5:37–6:07).
- The book's dates: "The the copyright date on it was 2000. And I think it actually published like fall of 99." (2:57)
- "Facebook has been sued multiple times now for deliberately, uh, you know, making their product addictive" (29:14–29:23).
- "all but the freezers in France keep going down because they're connected to the internet and the password is 1 2 3 4" (46:46–46:54).
- *The Pragmatic Programmer* being "an Amazon top 10 best seller" overall (9:05).

## Transcription Notes

Auto-generated captions: "Nathan Tups" for Nathan Toups (0:29), "Book Overflows" for Book Overflow (0:28), "Dyster" for Dijkstra (5:07), "Jerry Weineberg" for Jerry Weinberg (11:50), "meanantime" for mean time (49:10), "Wastrel Hall" likely *Wastrel Hall* (59:42), and "the S in IoT stands for security" is his joke at 46:33–46:41. Quotes above are left as transcribed; do not tidy them when citing.

## References

- [Video: Scrum Is a Foot Gun — Andy Hunt](https://youtu.be/Rkip12lCsHU) (Book Overflow). The same video is also titled "In the '70s, an Ad Said Programmers Were Obsolete — Andy Hunt" on the watch page.
- [Verbatim transcript](andy-hunt-interview-transcript.txt) — 512 timestamped segments, unedited.
