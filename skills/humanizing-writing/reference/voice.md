# Building a voice profile

Read this when someone asks you to learn their voice, to build or update
a voice profile, or to write "in my voice" when no profile exists yet.
A profile describes how one person writes, as counts and descriptions,
so a draft can follow their habits without copying their text. The
worked example is `examples/voice-profile-ashwin-sathian.md`.

## 1. Gather samples

Ask which of these the person wants. Use only what they agree to.

- **Links.** Fetch each page and keep only the text they wrote: drop
  navigation, comments by other people, quoted passages, and code. If a
  page will not load or needs a login, ask them to paste it or save it
  as a file.
- **Files or folders they name.** Read `.md`, `.txt` and `.html`
  directly. Convert `.docx` or `.pdf` with whatever tool is available,
  or ask for a plain-text export.
- **A search of their computer.** Only after they say yes, and only in
  places they approve. Suggest likely places: a blog or website repo,
  exported notes, a writing or documents folder, and commit messages
  (`git log --author="<their name>" --format=%B` in a repo they name).
  List what you find (path, date, word count) and read only the files
  they confirm. Do not open email, chat history, or private folders
  they did not name.

Aim for 3,000 words or more of the kind of writing the profile is for,
and 10,000 if they have it. Keep genres apart: if they send essays and
tutorials, measure each set on its own.

## 2. Keep only their own unassisted writing

Ask which pieces were written or edited with AI help, and leave those
out. A profile built on assisted text teaches the register this skill
removes. When nobody can say, prefer pieces from before late 2022, and
always leave out the assistant's side of chat transcripts, text written
with co-authors, templates, and quoted material.

## 3. Measure

```bash
python3 scripts/measure.py --join samples/*.md
```

This prints one column for the samples taken together. The counts the
profile needs are sentence length (median, mean, spread), the shares of
sentences of 5 or fewer words and of more than 25 and 40, questions,
sentences starting with a conjunction, dashes, contractions, and first
and second person per 1,000 words. Without Python, count 30 or more
sentences by hand: median length, how many are 5 words or fewer, how
many are questions, and how often dashes and contractions appear.

## 4. Read for what the numbers miss

Read a handful of pieces and describe, in your own words:

- How a piece opens and how it ends (a scene, a claim, a question, a
  summary, one short line).
- Stance: do they argue with themselves, concede, assert, joke?
- Person: I, we, or you, and to whom.
- Connectives and moves they repeat, and things they never do.

Quote no more than a few words of their writing. The profile should
work without any of their text in it.

## 5. Write the profile

Follow the example's sections: what it is based on (kinds of writing,
word counts, what was left out and why), the numbers, shape, stance,
sentence habits, what they never do, and what a model tends to get
wrong about them. Leave out private facts: other people's names,
employers, addresses.

## 6. Save it

Save it where the person chooses. Suggest a place outside the skill's
folder, because updating the skill replaces that folder: in Claude Code,
`~/.claude/voices/<name>.md`; for other agents, a `voices/` folder next
to where their skills are installed. Where there is no file system
(claude.ai), give them the file and suggest adding it to a Project's
knowledge so it is there each time.

When asked later to write in their voice, read the profile first.
Where it and `SKILL.md` disagree, the profile wins, except on inventing
facts.

## 7. Check a draft against it

```bash
python3 scripts/measure.py --against draft.md samples/*.md
```

This prints the samples and the draft side by side. Look at the two or
three counts where the draft is furthest from the samples, and revise
toward the samples only where the content allows. Expect the draft to
stay different: published studies of style imitation (listed in the
example profile) find that model drafts remain measurably unlike their
authors, however the style is supplied. Tell the person to expect to
edit the draft.
