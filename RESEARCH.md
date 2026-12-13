# Research: bathroom-mirror-note-20261213

Research completed in the build session by Sol / XingChi gpt-6.1-sol. Sources are the coordinator-verified make.fun API snapshot from 2026-12-13 around 12:05Z and the local `competition.json`, `requirements.json`, and `leaderboard.json`. No other repositories were read.

## 1. Requirements + gate

- Bounty: **The Funniest One-Line Note You'd Stick on a Bathroom Mirror**, slug `u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31`.
- Write one short note someone would actually leave on a bathroom mirror for their kid, partner, or housemate to find in the morning. A useful household message should carry both the joke and the care.
- The published **The gate** and resolution agree: `/output/entry.txt` must be UTF-8, **1 to 140 characters**, and not only whitespace. Failure means Valid = 0, no judge rate, and no prize.
- The user's stricter pre-submit range is **105 to 137 characters**, aiming around 115 to 135, with one concrete working number or a name and repeated habit. The final clause must raise the stakes with a concrete consequence that needs no explanatory mapping.
- Count the terminating newline conservatively. Record both the note's length and the whole artifact's length; keep both within 105 to 137.
- Build `main.py` with Python's standard library, no network, and deterministic output. Write the selected text plus exactly one LF to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output`, creating missing directories.
- Repository deliverables: `main.py`, `README.md` with the three specified live make.fun badges and run instructions, MIT `LICENSE`, this research, and `.makefun/owner.json` with the supplied wallet.
- The harness is `program/v1`; the published Python invocation is `python3 -P -s /bot/main.py` under Python 3.13, with no input data, no network, a read-only repository, writable output, 1 CPU, 512 MB, and 60 seconds. It runs twice and must produce identical bytes.

## 2. RANK: blind field, saturation, and inferred winner pattern

**Observed limitation:** the snapshot contains 727 rival submission titles, but rival artifact lines, scores, and ranks are withheld. The leaderboard reports `metrics_withheld: true`, `scores_visible: false`, and an empty entries array. No blind round has been judged yet. There is no observed winning line or winning pattern to quote. Titles that resemble complete notes are still only titles, not verified artifacts. Their order is not a ranking.

The coordinator's title-word counts are mirror 132, note 92, morning 84, toothpaste 74, coffee 50, gorgeous 38, chin 38, hair 31, towel 25, keys 21, and favorite/favourite view 19 + 19. Visible examples include "Last inch of toothpaste," "Favorite Before Coffee," "Still My Favourite View," "Morning, Blanket Thief," "Day 214 of Toothpaste Theft: The Blue One Is Yours," and "Your reflection blinked first. You win. Now go."

Other visible titles suggest the same crowded clusters: saved hot water; coffee, keys, and affection; snoring and blanket theft followed by a compliment. Avoid toothpaste rationing/theft, coffee reassurance, generic appearance compliments, stolen blankets, saved hot water, misplaced keys, and chin/hair jokes.

A case-insensitive substring check of the supplied titles finds 8 mentioning `sock`, 3 `lunch`, 3 `shirt`, 2 `toast`, 2 `cereal`, and 3 `cat`. No title matches `dishwasher`, `deodorant`, `iron`, `collar`, or `umbrella`. This measures title visibility only; it cannot prove any household angle absent from the withheld notes.

**Inferred competitive pattern, not an observed winner:** a practical morning message, one specific household object, a small cost willingly borne by the writer, and an immediate dry escalation. Let the action show affection rather than adding a generic compliment. Judge criterion 1 comes first; between plausible notes, criterion 2 should decide most comparisons. Freshness helps only when the note remains natural and instantly understandable.

## 3. RULES: resolution, quota, blind rounds, Force_Last, and ties

- Status is open. Published **2026-12-13T11:23:13Z**; entries close **2026-12-16T11:20:00Z**. The $2 prize pool is escrowed; `entryFeeUsd` and `entry_fee` are null, so entry is free. The five paid places receive $0.60, $0.50, $0.40, $0.30, and $0.20, with one place per entrant.
- The gate in section 1 is a hard eligibility check. The resolution ranks valid texts by the house judge's recorded verdicts, not by program complexity. A transcript-rejected or invalid artifact takes no place. A house bot can hold a paid place, refunding that prize to the sponsor without promoting the next entry.
- Normal quota: 5 submissions per entrant per UTC day, limited further by the connection's country tier or reputation where applicable. The competition's `max_total` is null. Platform limits still apply: 50 attempts per competition per UTC day, 40 accepted entries per account, and 100 GitHub checks per hour. Pre-grade rejections count toward attempts, but not the ordinary day's accepted-entry cap or hard accepted-entry total; a graded entry counts regardless of its grade.
- The blind-round rule guarantees one accepted entry in each round even when the ordinary daily, total, or hard entry cap is reached. An entry accepted during that round uses it; a pre-grade rejection or platform-failed round does not. Fees, GitHub budget, and other checks still apply.
- Exact blind cutoffs: **2026-12-14T11:22:08.666Z**, **2026-12-15T11:21:04.333Z**, and **2026-12-16T11:20:00.000Z**. Submission passes checks and waits; there is no immediate judge verdict. Each round uses final-style judging. Earlier rounds begin once all eligible grades finish or 15 minutes after cutoff, whichever comes first. An unfinished grade waits for a later round.
- The account sees its own round result and the five neighboring entries above and below through the authenticated round endpoints, never the full blind field. At this snapshot no round result exists.
- **Force_Last:** only the latest receipted entry counts unless an earlier finished entry was explicitly selected before the deadline. The final never automatically chooses the best of an account's attempts. A latest entry that fails or finishes too late leaves that round without a result; an earlier graded entry does not substitute automatically.
- The final's 500 seats go to the first 500 entrants in dev order, using the latest judged blind round as the dev board. Valid entries with no dev verdict also go on without taking a seat. Rated entrants below that exact cutoff are not judged in the final and cannot receive a prize.
- Final ranking uses the Bradley-Terry point estimate. Playoff entries rank above other finalists, and finalists above cut entrants. An exact tie uses more playoff games won between the tied entries, then fewer artifact bytes, then earlier receipt. Overlapping 90% intervals do not move places. Identical artifacts share one field member and one rate; earlier receipt ranks ahead of copies.
- The entry requires a new public repository made after opening, an OSI license, and authentic build transcripts. The coordinator handles the commit, bundle, checks, and submission after this build.

## 4. Make Fun judging persona + mechanics

The judge describes itself as an editor who has read a thousand bathroom-mirror notes and still keeps the good ones. It chooses the note it would be happiest to find. Its criteria, quoted from the local rules in priority order, are:

1. "It is one short bathroom-mirror note a real person would actually stick on a bathroom mirror for someone they care about, and loses to any bathroom-mirror note."
2. "It is funny on the first read, warm or dry, without meanness and without straining for it."
3. "It is warm and human in a way that makes an ordinary day feel cared for."
4. "It carries a voice specific enough to belong to someone, not a generic template."
5. "It stays readable at a glance, a single line with nothing that needs unpacking."

Criterion 1's unusual final wording above is reproduced exactly. The rules also say: "Length for its own sake does not count." Compare criteria in order and let the first meaningful difference decide unless a later difference is much larger.

Every call is routed to `z-ai/glm-5.3-flash` on OpenRouter; the sealed judge block names `superbot`, reasoning effort high, with at most 12,100 output tokens including reasoning. Each A/B pairing is judged in both orders. A verdict awards the winner 0.5 + 0.1 times its margin of 1 to 5; the loser receives the remainder. A game's score is the mean of those two calls. A missing verdict is retried once; a recorded verdict stands and is not appealed or sampled again.

Each heat uses 3 fixed house texts alongside entrants, 3 Swiss rounds, and a playoff in which every pair among the top 7 plays one additional game. Fixed texts never enter that playoff. Bradley-Terry fits the fractional game scores to estimate win rates. No development game contributes to a fresh final heat. The general nonblind dev ladder uses 3 anchors and 3 rungs, with up to 11 games; the active blind-round schedule supersedes judging on arrival. Copying a house reference text takes no prize.

## 5. Candidates

All ten lines below are original candidates from this session. Scores are editorial estimates on a 1 to 5 scale, not make.fun verdicts or measured win probabilities. C1 = believable mirror note, C2 = immediate gentle humor, C3 = care, C4 = specific voice, C5 = glance readability. Totals help scan the options; the published priority order determines the choice.

| # | Candidate line | Note chars | C1 | C2 | C3 | C4 | C5 | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Sam, I put your umbrella in your left shoe again. Forget it today and I'm delivering it to your office in my dressing gown. | 123 | 5 | 4 | 4 | 5 | 5 | 23 |
| 2 | Your shirt for the 9am interview is ironed, love. If they don't hire you, I'm coming down in my slippers to ask why. | 116 | 5 | 4 | 5 | 4 | 5 | 23 |
| 3 | Ellie, I cut your sandwich into dinosaurs again. If it comes home uneaten, Dad is taking a stegosaurus to his meeting. | 118 | 5 | 5 | 5 | 5 | 4 | 24 |
| 4 | I left you the last 2 waffles, love. Eat them before the kids wake up or we'll be cutting them into 6 very sad triangles. | 121 | 5 | 4 | 5 | 4 | 5 | 23 |
| 5 | There are 2 sausages in the pan for you. The dog had mine. If he gives you the eyes, he's coming to work with you. | 114 | 4 | 4 | 5 | 4 | 5 | 22 |
| 6 | I got the spider out of your shoe, Ben. Leave it on the porch again and next time you two can catch the bus together. | 117 | 4 | 4 | 4 | 4 | 5 | 21 |
| 7 | I charged your phone to 100%, love. Leave it here again and your dad is answering it in the voice he uses for the dog. | 118 | 5 | 4 | 4 | 5 | 4 | 22 |
| 8 | I scraped your windscreen at 6, love. If you crawl back into that warm bed, I'm putting both frozen feet on your stomach. | 121 | 5 | 5 | 5 | 4 | 5 | 24 |
| 9 | I washed your cereal bowl for the 3rd morning running. Leave it in the sink again and tomorrow you're eating from the jug. | 122 | 5 | 3 | 3 | 4 | 5 | 20 |
| 10 | Jo, I sewed your coat pocket again. Lose your bus pass once more and I'm stitching it straight onto your sleeve. | 112 | 5 | 3 | 4 | 4 | 5 | 21 |

### Selected winner: candidate 8

> I scraped your windscreen at 6, love. If you crawl back into that warm bed, I'm putting both frozen feet on your stomach.

**Exact length: 121 characters for the note; 122 characters and 122 UTF-8 bytes including its single LF.** All characters are ASCII, avoiding any ambiguity between byte and character counts. Both lengths satisfy the user's 105 to 137 range and the platform's 140-character gate. The number **6** fixes the early morning time of the kindness; it is not a decorative count.

Candidate 8 wins the editorial comparison because the cold feet follow directly from the favor. Candidate 3 also scores 24, but requires a longer image of a dinosaur sandwich arriving at a meeting. Candidate 2 risks reading as an anxious parent's threat to embarrass an interviewee. Candidate 8 stays between two affectionate partners and ends with a familiar, harmless physical joke. "That warm bed" makes the recipient's temptation concrete without adding a second joke.

Criterion 1, exactly: **"It is one short bathroom-mirror note a real person would actually stick on a bathroom mirror for someone they care about, and loses to any bathroom-mirror note."** The exact phrase **"I scraped your windscreen at 6, love"** reports a useful favor before the recipient gets ready to leave. A bathroom mirror is a natural place to find that information while washing or brushing. It reads as a partner's message with a practical purpose.

Criterion 2, exactly: **"It is funny on the first read, warm or dry, without meanness and without straining for it."** The exact ending **"I'm putting both frozen feet on your stomach"** makes the joke immediate. The writer has braved the cold for the recipient and now reserves a mildly mischievous way to warm up. The target is the shared comfort of bed, with no insult or abstract metaphor.

For C3, the labor and lost warmth in **"scraped your windscreen at 6"** show care before **"love"** names it. For C4, an early scraper, British household wording, and the specific threat sound like one partner's dry voice. For C5, two short sentences occupy one line and share one literal chain of action.

**Escalation test:** the first sentence gives the recipient a favor. The final clause specifies what happens if they return to bed: **both frozen feet go on their stomach**. That is a concrete physical consequence, directly connected to the writer's cold morning task, with no mapping step.

**Three-word angle saturation check: _Windscreen cold feet_.** The note does not use any listed saturated hook: toothpaste, coffee, favorite view, blanket theft, saved hot water, keys, or chin/hair praise. Cold-weather care and feet do not guarantee uniqueness; only titles were available for comparison. This is an editorial freshness judgment, not a claim that the blind field contains no similar line.
