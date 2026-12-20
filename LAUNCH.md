# Launch post — Syllabus GPT

## X / Twitter

I turned my entire engineering syllabus into a Claude tutor.

Pick subject → pick unit → pick a mode (explain, simplify, solved problems, study plan, memory tricks) → a syllabus-grounded answer streams in.

Built it in 2023 on claude-1, one of the earliest Claude apps. Now rebuilt on Claude Opus 5.5.

github.com/myselfshravan/Syllabus-GPT

## LinkedIn

**Every engineering student has the same problem: the syllabus says one thing and ChatGPT answers another.**

So in 2023, back when Claude was still `claude-1`, I built Syllabus GPT, and I've now rebuilt it on Claude Opus 5.5.

It turns the official university syllabus into an on-demand tutor:

- **Pick a subject and unit**: DCN, Algorithms, AI, Operating Systems. 20 units, word for word from the syllabus
- **Pick a study mode**: topic breakdown, full unit walkthrough, simplify with analogies, real-world examples, a study schedule, memorisation techniques, or your own question
- **Get a grounded answer**: the exact unit text goes with every request, so Claude teaches what is examined, with step-by-step solved problems where the syllabus asks for them
- **Live streaming**, with a server-side refusal fallback

Python + Streamlit + the Anthropic Messages API, about 100 lines of app code, fully tested, MIT licensed. Fork it, drop in your own university's syllabus, and every student in your class gets a tutor that knows the exam.

#AI #Claude #Anthropic #EdTech #Python #Streamlit #BuildInPublic
