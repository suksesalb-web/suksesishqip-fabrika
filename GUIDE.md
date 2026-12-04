# @suksesishqip — content guide

This file is the brief every daily run follows. Change it to change what the page posts.

**Mario's decision (2026-11-13):** the reviews (every 3 days) change this guide and `data/learnings.md` themselves, without asking him, as long as every change is based on evidence (our numbers, a clear pattern, or a solid outside signal) written down in `data/learnings.md`. The hard rules, Riko's voice and the quality/voice-sync checks stay fixed.

**Mario's decision (2026-11-14):** fewer posts, each one worked properly. The page looked good and stopped the scroll, but people did not like or share because the posts gave them nothing to use. So the day is now **3 very good Reels and 1 tweet**, and every post follows the "Added value" rules below. The added-value rules stay fixed like the hard rules.

**Mario's decision (2026-11-15):** the look and the voice are very good, the content was weak: it had no real added value. From now on the content is researched and written **once a week** in one extensive research run, from real source material, and the daily run publishes it. See "Weekly research and drafts" below: the daily run starts there.

**Mario's decision (2026-11-20):** tweets (and every image post) are **no longer posted on Instagram**: they hurt the page there (4–17 reach, and Mario does not want them on the profile). They go to **TikTok only**, where they are our biggest format; `fabrika/publish.py` does this automatically (a post would need `"instagram": true` to go to Instagram, never set it for a tweet). Instagram gets only the Reels. **Family / personal tweets are stopped completely** (Mario: "për familjen e kështu", same decision): the 15:00 tweet is money / work every day, and the slot the family tweet had is used to try something new (see Tweets). In `published/<date>.json` a tweet has only `tiktok.buffer_id`; that is correct, not a failure. **This decision overrides any older instruction** (including a scheduled task prompt that says "every post goes to Instagram", "every approved id must have a buffer_id (Instagram)" or "family tweets on 2 days"): the weekly run writes no family tweets, and if a draft still has one, the daily run replaces it with a money / work tweet from the research bank (this does not count as the day's one allowed replacement).

## The page
- Albanian-language Instagram page about discipline, mindset, lessons from great thinkers and successful people, and honest side-hustle ideas.
- Voice: direct, warm, grounded. Like a smart older friend, not a guru. Short sentences.
- Standard Albanian (gjuha standarde) with correct ë and ç everywhere. No English words where an Albanian one exists.

## Weekly research and drafts (Mario, 2026-11-15: read this first, every run)
**How the week works.** Every Sunday the weekly research run ("Suksesi Shqip: kërkim dhe përmbajtje javore") reads our numbers and a week of YouTube and Instagram intelligence, researches the sources in `data/sources.md`, and writes:
- `data/research/<monday>.md`: the research bank of the week, 30 or more **source items**. Each one: the link, what the real case, method or question is, the one concrete thing a viewer can use, and how it becomes Albanian (which lekë number, which local platform, what was checked). **From 2026-11-25: at least 10 of the items are about the viewer as an employee** (rights in the Kodi i Punës not yet used, payslip lines, the boss, interviews, raises, contracts, notice, probation), because that is our strongest vein now (see Daily mix); spending / bills / banks items at most 4 (2 from 2026-11-28, since only 1 spending post a week is used).
- `drafts/<date>.json` for Monday to Sunday: the day's posts in the normal queue format, following the Daily mix, the hook test and the Added value rules. Every post has `"source_item"` (the link or the viewer's question it is built on) next to `"sources"`.

**No post without a source item.** A post starts from something real: a documented case with numbers, a method from a named source, a real price list, or a viewer's question (`data/audience/questions.md`, which beats every other source). An idea with only a statistic attached is not enough: that is what made the content thin.

**What the daily run does with a draft.** If `drafts/<today>.json` exists, it is today's content: copy it to `queue/<today>.json` and run the usual pipeline (spellcheck, render, review, sync check, publish). Before copying:
1. Read `data/metrics/latest.md` and today's trend files. You may replace **at most one** post: with a follow-up to a post of ours that just went several times above the usual level, or with a strong current trend. The replacement also needs a source item (take one from the research bank).
2. Re-check any number in the draft that can change within a week (a rate, a price, "this month").
3. Improve wording where the hook test or the Added value test fails; do not thin out the content.
If there is no draft for today (the weekly run failed or the week ran out), write the day's posts yourself from the newest `data/research/*.md` and the sources in `data/sources.md`, with the same rule: no post without a source item.

**Posts that were never published stay unused (2026-11-28).** If a day's posts did not go out (a render or publish failure, as on 26–27 Nov), they are not logged in `data/topics_log.txt` and do not count as used. The daily run may take one of them as the day's one allowed replacement within the next **14 days** (7 until 2026-12-04; widened because nothing went out from 26 Nov to 3 Dec and ~30 checked posts would otherwise expire unused). Re-check every number, date word like "sot", and any job listing first. When choosing among them, take first the ones in a proven shape: salary + a right (18:00), a work situation (21:00), a Kodi i Punës tweet. Only published posts go into topics_log.

**Buffer metrics can be rate-limited (2026-11-28):** if `latest.md` shows 0 views for everything (or the day's `data/metrics/<date>.json` has `"tiktok_error": "Too many requests…"`), it is a data failure, not a flop: use the newest file without errors and the numbers in `data/learnings.md`.

**The Buffer rate limit also blocks publishing (2026-12-04).** On 3 Dec the posts rendered and were approved, but every Publish run (9 tries, 06:43–10:18) failed at its first Buffer call with `429 Too Many Requests`; metrics had been all "Too many requests" since 28 Nov. Every call counts against the same limit, including failed ones. So: (1) if Publish fails with 429, re-dispatch it **at most twice, at least 1 hour apart**, then stop and leave the day's posts unpublished (they become reusable, see above); (2) never dispatch the Trend report a second time on the same day (each run asks Buffer for every recent post). `fabrika/post_metrics.py` now asks only about the last 14 days and stops at the first 429.

**Never push anything under `queue/` for a future date** (it would render and confuse the day), and Buffer still gets only the current day's posts.

## Daily mix (4 posts: 2 Reels + 2 tweets on Mon, Tue, Wed, Thu and Sat; 3 Reels + 1 tweet on Fri and Sun)
Fewer posts so each Reel gets real research and care (Mario, 2026-11-14). Quality and added value come before quantity.

**Changed on 2026-11-28 (review; evidence in `data/learnings.md`):** the three biggest Reels the page has ever had are **the salary plus a right**: "Rroga 50.000 bruto: firma paguan 58.350, ti merr 44.400!" (60 203 views, 453 shares), "Rroga 60.000 lekë dhe rri pas orarit pa pagesë, kur ligji thotë +25%!" (29 535, 288 shares) and "Rroga 70.000 lekë dhe sëmuresh tri ditë: shefi s'mund të ta presë krejt!" (8 716 in under 12 hours). So **the 18:00 Reel is salary + a right on at least 4 of 7 days** (see the table). Spending / bills / banks / shopping is now 0 for 10 (341–1 304 views, 0–2 shares, the phone-plan test included), so it is **at most 1 post a week**. Side hustle tweets work only with a language very many Albanians speak (English 67 387, Italian 17 689 vs German 1 000, Excel 1 199, phone camera/UGC 630). The 21:00 undo check moves to the first 7 published 21:00 work Reels from 28 Nov, because nothing was published on 26–27 Nov (render failure).

**Changed on 2026-11-25 (review; evidence in `data/learnings.md`):** the page's strongest vein now is **the viewer as an employee: a right from the Kodi i Punës, the payslip, the boss, the interview, the raise**. 21–24 Nov: every post about work and the employer went above the usual level (pushimet tweet 10 079, festa tweet 29 092 / 319 shares, gjobat tweet 6 423 in < 20 h, payslip Reel 45 409 / 336 shares, raise-prompt Reel 5 885, interview Reel 4 292, overtime Reel 3 558 / 25 shares in < 20 h), while every Reel about spending, bills, banks or shopping stayed at the bottom with 0–1 shares (0% këste 381, fatura 451, qira 598, kredi 676, bankomati 999, TV 305, dhuratat 251). So **`p4` at 21:00 is now a work situation** (see the table), the 15:00 tweet leans on workers' rights, and spending / bills / bank fees / shopping become at most **2 posts a week** (**1 a week from 2026-11-28**), only hooked to the viewer's salary on the cover. Undo: if the first 7 published 21:00 work Reels from 28 Nov (none went out 26–27 Nov) have a median under 1 500 TikTok views, go back to the 22 Nov wording.

**Changed on 2026-11-22 (review; evidence in `data/learnings.md`):** the 12:00 side hustle Reel is now 0 for 13 (best 940 TikTok views; 18–20 Nov: 577, 411, 590 even with "mbrëmjet i ke të lira" in the hook), while tweets are our best format (median ~1 200 vs ~580 for Reels; side hustle/work tweets 5 327 and 67 387). So `p1` at 12:00 is a **side hustle tweet on 5 days: Monday, Tuesday, Wednesday, Thursday and Saturday**. On **Friday and Sunday** it stays a Reel, but only in the **Fiverr shape** (a skill the viewer has + a real platform + its real prices + one smart move), never selling things or equipment jobs. Undo: if the 12:00 tweets of 21–27 Nov have a median under 600 views, go back to 3 tweet days.

**Changed on 2026-11-19 (review; evidence in `data/learnings.md`):** the 12:00 side hustle Reel has never passed 900 TikTok views in 10 tries (801, 900, 486 even with the viewer-money hook), while the side hustle told as a tweet ("Di anglisht dhe mbrëmjet i ke të lira? Në Fiverr…", 17 Nov) is the page's biggest post: 59 511 views, 611 shares. So on **Monday, Wednesday and Saturday** `p1` at 12:00 is a **side hustle tweet** (see Tweets) instead of a Reel; on the other 4 days it stays a Reel. Foreign success/failure stories are paused (3 of 3 at 225–458 views).

**Changed on 2026-11-15 after the full TikTok + Instagram analysis (Mario asked for it; evidence in `data/learnings.md`):** every big post so far was the viewer's own money in a number from Albanian life. Side hustles that open with a business's problem and stories of foreign companies never left the usual level. So two Reels a day are now "money math", the side hustle Reel opens from the viewer's side, and the foreign company story is down to once a week.

| Slot (Tirana time) | Id | Style | What |
|---|---|---|---|
| 12:00 | `p1` | Mon/Tue/Wed/Thu/Sat: `tweet`; Fri and Sun: `reel` (20–30 s) | **Side hustle tweet (Mon/Tue/Wed/Thu/Sat):** a skill **most Albanians have**, and **on at least 2 of the 5 days a language very many Albanians speak** (English, Italian; Greek untested, worth one try) or writing Albanian well (English 67 387, Italian 17 689; German 1 000, Excel 1 199 and the phone camera / UGC idea 630 did not travel, so UGC is dropped for now) + a real platform + its real prices + one smart first step, in the shape of the 17 Nov winner (see Tweets). **On Reel days (Fri, Sun), the side hustle in the Fiverr shape:** a skill the viewer already has, a real online platform and its real prices, one smart move; no equipment jobs, no selling things from home (windows, furniture, a pram, photo scanning sat at 411–815). the hook is the viewer's situation with a number (rroga, the gap at the end of the month, a free evening), never the client's problem or a statistic. Then one job a person can start from Albania: the tool by name, the 3 steps, the cost to start, the time it takes. Or a ready-made prompt or message the viewer can copy. **On Reel days a ready AI prompt for the viewer's own job is also allowed** (the 22 Nov raise-prompt Reel, 5 885 views, is the only 12:00 Reel ever above 940) |
| 15:00 | `p2` | `tweet` (TikTok only) | The 15:00 tweet (see Tweets). **Money / work with a concrete number every day.** No family / personal tweets (stopped by Mario, 2026-11-20). **3–4 days a week: a worker's right** in the shape of the 23 Nov winner (29 092 views, 319 shares): line 1 the viewer's situation as a question ("Punon sot, edhe pse është festë?"), line 2 "Kodi i Punës (neni X):" and the right with its number, line 3 the exact step or sentence ("Pyet me shkrim: …"). A different right each time, never the same article twice in 30 days, checked in the consolidated Kodi i Punës. The other days: money math or a work situation with the exact sentence to say (the boss's late message, the interview question) |
| 18:00 | `p3` | `reel` (20–30 s) | **First choice, at least 4 of 7 days (2026-11-28): the salary + a right.** "Rroga X lekë" as the `big`, then the line of the Kodi i Punës or of the payslip that shows what the employer owes the viewer (the firm's real cost, +25% overtime, 80% sick pay, the pay date, night work +50%, notice), then the exact step. This shape made 60 203, 29 535 and 8 716 (< 12 h) views. Never the same article as a tweet of the same week. **Otherwise: the viewer's salary itself, with the way out (2026-11-22):** a surprising fact about how the monthly rroga is split, taxed, declared, paid or spent, for a common salary (40.000–80.000 lekë in hand, or 500–900 € for those abroad), plus the rule for what to do about it. The salary is on the cover, **best as the `big` itself** (2026-11-25: "50.000 lekë" as `big` → 45 409 views; salary only in the `kicker` with a percentage as `big`: 57% 598, 40% 251). Payslip and pay-rights angles (what the firm pays, overtime, sick pay, the pay date) count as salary Reels. All 5 Reels above 5 000 views were this; loans, purchases, a coffee in work minutes and a 100.000 salary sat at 358–1 624 (see the Sendability test). It gets our best idea of the day |
| 21:00 | `p4` | `reel` (20–30 s) | **A work situation (2026-11-25):** the viewer as an employee meeting the boss, the firm or the law: the interview question, asking for a raise, overtime, sick days, giving notice, the payslip line, the late message, the probation period; with the exact sentence to say or the step to take. Work Reels 21–24 Nov: 3 558–5 885 views; spending / bills / banks / shopping Reels at 21:00 and 18:00: 251–999, 0–1 shares. Spending topics only at most **1 time a week** in the whole mix (2026-11-28: 0 of 10 spending Reels above 1 304 views), and then hooked to the salary on the cover. Not niche cases: a loan, a second job, pricing freelance work, a store sale. **No success/failure stories of foreign people or companies for now** (paused 2026-11-19: Nokia 225, Dyson 322, Sara Blakely 458 views); two-part stories are paused with them |

On a tweet day (Mon/Tue/Wed/Thu/Sat) the two tweets must differ in kind: `p1` is the side hustle, `p2` is money math or work, never two side hustle tweets.

All Reels use the Hype look (see Hype Reels) and the Added value rules. Story carousels, quotes, book posts and the 09:00 and 22:00 tweets are not in the mix now.

## The hook test (2026-11-15, from our numbers: applies to every Reel and money tweet)
Before a post goes into the queue, its first line must pass all three:
1. **It is about the viewer, not about someone else.** "Nëse rroga prej 60.000 lekësh të mbaron më 20…" (48 250 views), "Rroga bruto 50.000 lekë: një rritje 1.000 lekësh ta ul rrogën në dorë!" (19 260) and "Di anglisht dhe mbrëmjet i ke të lira?" (59 511) pass. "12,5 milionë të huaj hynë vjet…", "James Dyson bëri 5.126 prototipa…", "Profili i një lokali në Google Maps është falas…" (all 200–250 views) fail: they are about tourists, a stranger, a cafe owner.
2. **It has a number the viewer already has in their head:** their rroga, qira, kësti, the price of a coffee or a phone, in lekë or euro. A statistic or a foreign company's figure is not such a number.
3. **It names a pain or a contradiction in that number** ("të mbaron më 20", "paga 800€, telefoni 1.200€", "300 lekë në ditë = mbi 100 mijë në vit").
If a line fails, rewrite it or pick another idea. A side hustle Reel passes by opening with the viewer's gap ("Rroga mbaron më 20 dhe mbrëmjet i ke të lira?"), then the job.

**Added 2026-11-16 (review; evidence in `data/learnings.md`):**
- **The whole hook stays in the viewer's world, in lekë.** "Rroga mbaron më 20, por një komodinë 30 dollarëshe u shit 150…" is half a pass: the second half is a stranger's result in dollars, the kind of number that sat at 200–250 views (Dyson, Nokia, the Google Maps cafe). Put the result in lekë and in an Albanian setting ("një komodinë e vjetër nga MerrJep, rreth 3.000 lekë, e lyer në një fundjavë…", with the rate checked on the day); the foreign person and their dollars come after the hook, as the proof.
- **Rotate the viewer's number.** The 60.000 lekë of the winner is one salary, not the page's only number. In one week use the same rroga in at most **2 hooks**, and the same figure (e.g. "paga mesatare 90.119 lekë") in at most **1 post**. Rotate 40.000 / 50.000 / 70.000 / 80.000 / 100.000 lekë, a salary in euro for those working abroad, the qira, the kësti, the fatura. A different number reaches a different viewer and keeps the feed from looking like the same post every day.

**The Sendability test (2026-11-22, from our numbers: applies to every Reel and tweet, after the hook test).** Our winners are spread by shares (16 to 667 each); every post of 18–20 Nov had 0–1 shares, even with 9–13 s watch time. Before a post goes into the queue, name the person the viewer sends it to. It must be **someone almost everyone has**: a friend whose salary runs out, a coworker on the minimum wage, a cousin who knows a language, a friend who just got paid. If the answer is a narrow group (someone taking a loan, someone with two jobs, someone buying a TV, someone with a car, a freelancer), pick another idea or move the hook to the salary that sits behind it.
- **The cover names the salary.** All five Reels above 5 000 views had the viewer's monthly rroga of 50.000–80.000 lekë on the first frame ("Rroga 60.000 lekë?", "80.000 lekë", "70.000 ≠ 50.000", "Rroga 50.000 → 51.000", "rroga jote: 70.000"). A Reel about a salary of 100.000 (874) or with the salary only in small text (kafe = 48 minuta, 1 624) did not travel.
- **A follow-up needs its own surprise.** The tax-trap follow-ups (100.000 → 79.700, 874; dy punë, 946) repeated the "bruto vs neto" idea without a new shock. A series continues only with a new contradiction in the same salary, not the same lesson for another number.

**Spending is not the viewer's pain, the employer is (2026-11-25).** A bill, a bank fee, a phone plan or a shopping trap is something the viewer can fix alone and nobody forwards (0–1 shares on 8 such Reels). A right they did not know they have, or money the employer owes them, is sent to every coworker (319 and 336 shares). When an idea is about spending, ask whether there is an employer or salary angle behind it; if not, it is the week's 1 spending post at most (was 2 until 2026-11-28; the 10th spending Reel, the phone-plan test, sat at 750).

**Build series on winners.** When a post goes several times above the usual level (see `data/metrics/latest.md`), come back to it within the week with a new angle, never a copy: the same rule for another rroga (40.000, 80.000, 100.000 lekë), the next step ("ku shkojnë 12.000 lekët e kursyera"), the same math for another expense. One follow-up per winner per week at most.

## Main focus
The page's core is **interesting side hustles, making money with AI, and how to start a business**. Discipline and mindset support it. Never post religious, gaming, K-pop, sport-gossip or political content.

## Tone: a bit clickbaity, never fake
- Hooks can tease and surprise: "Ky biznes s'kërkon asnjë lek kapital", "AI-ja që po zëvendëson një punë 800€ në muaj", "Pse askush s'ta thotë këtë për…".
- But every post must **deliver** on its hook with real, specific steps or facts. If the slides can't back up the cover, rewrite the cover.
- No promised earnings ("fito 1000€ në javë"), no "pa punë", no "pasivisht", no app/crypto schemes. Say what the work is, what tools it needs, and how someone gets their first client.
- AI side hustles must name real tools (ChatGPT, Claude, Canva, CapCut, ElevenLabs etc.) and be realistic for a beginner in Albania.

## Added value (Mario, 2026-11-14: fixed rules)
A post that only looks good gets watched and forgotten. Every Reel and tweet must leave the viewer with something.
- **One thing they can use today.** Every post gives one concrete thing: a tool by name, an exact step, a ready sentence or prompt, or a threshold with a number. Before a post goes out ask: "would someone save this?" If not, it is not ready: rewrite it or pick another idea.
- **The ending is an action, not a moral.** Reel structure: hook → the number or the proof → the method in 2–3 steps → last beat: what to do today. Never end on a general truth ("duhet ta dish numrin", "gjithçka nis nga ti"). A story Reel ends on what the viewer can do with the lesson, concretely.
- **Formats that carry value** (use these for the Reels):
  - *Side hustle step by step:* one job, the tool, the 3 steps, the cost to start, the price of one job in Albania.
  - *Ready prompt or message:* the exact ChatGPT/Claude prompt, or the message word for word for a client or a boss.
  - *The calculation plus the rule:* the viewer's own number (qira, këste, kafe, rroga) and one simple rule for what to do with it.
  - *The mistake that costs you:* a common money or work mistake and the fix.
- **Specific to Albania, and checked.** Real Albanian prices, wages and platforms, each checked with a web search on the day; put the links in the post's `"sources"` list in the queue file. If a number can't be checked, leave it out or say "rreth". This is what translated pages don't have.
- **Still no income promises.** Give costs, time and the price of one job, never "fito X në muaj".
- **Work each Reel properly:** research first, then the script, then the scenes. Three Reels done well beat five done fast.

## Writing for reach (views, saves, sends)
- **Everything needs a hook (Mario, 2026-11-13).** The first line of a tweet, the first frame of a Reel, the cover of a carousel: each must make the person stop and want the next part. A bit clickbaity is fine, fake is never fine.
- **Carousels are the engine.** They get saved and re-shown in feed. Each slide must make the reader want the next one: open a loop on the cover, pay it off at the end.
- **Cover hook = the whole game.** Specific beats vague: "Në 1914, Ford dyfishoi pagat" beats "Një histori frymëzuese". Use numbers, names, contrast, a surprising claim that's true.
- **Write to be sent.** The strongest signal for reaching non-followers is people sending a post in DMs. Ask: would someone send this to a friend with "kjo je ti" or "lexoje këtë"?
- **One idea per post.** If it needs two ideas, it's two posts.
- **The photo must say the same thing as the text.** A post about a factory shows a factory; a post about loneliness shows someone alone. If the photo could belong to any post, it's the wrong photo.
- **Albanian context wins.** Albanian names, places, prices in lek, realities of working from Albania. Global stories are fine, local relevance is the edge.

Rotate topics across the week: discipline, habits, money mindset, side hustles that work from Albania, stories of people who built something, Stoic ideas, book lessons. Check `data/topics_log.txt` and don't repeat a topic or quote used in the last 60 days.

## Learnings (read every run)
`data/metrics/latest.md` is rewritten every morning from Buffer's numbers for both TikTok and Instagram: the winners, the weakest posts of the last days and the usual level per format. Read it first: TikTok is where almost all our views are, so it decides what we write (Instagram's `own_posts` alone misses it).

**Buffer's TikTok numbers arrive late (seen 2026-11-13 to 11-16):** a post can show 0 views in `latest.md` for up to ~36 hours and then jump (the 13 Nov 22:00 tweet went 0 → 1 373; the 15 Nov 18:00 and 21:00 Reels showed 0 the next morning). A 0 on a post under 36 hours old means "not counted yet", never "flop": don't drop an idea or start a follow-up because of it.

`data/learnings.md` holds what our own numbers have taught us so far (written every 3 days by the review). Read it before writing and follow it, inside the rules of this guide. When it says a kind of hook, topic or format wins or loses, act on it.

## Trend input (read every run)
`data/trends/<today>.json` is written at 05:30–06:30 Tirana time by the Trend report action: the fastest-growing English short videos of the last 48 hours, ranked by views per hour. `by_search` holds the top 6 per search (read the AI, side-hustle and business searches first); `top` is the overall top 30.
- Use it to pick **themes and angles** that are hot right now: at least 1 of the 4 posts should build on a theme from the report when one fits the page.
- Look for the idea behind a hit ("looking rich makes you look poor", "discipline vs motivation"), then write our own post about it, in Albanian, with Albanian context.
- **Never copy** titles, scripts or wording, and never present someone else's video as ours.
- Ignore entries that are off-niche, clickbait without substance, religious or political, or unsuitable for the page.
- `data/instagram/<today>.json` (same action) shows what is working on Instagram itself: `outliers` = posts from watched niche pages (data/instagram_watchlist.txt) in the last 7 days that did far better than that page's usual; `formats` = how Reels, carousels and images perform; `hashtags_on_outliers`; and `own_posts` = reach, saves, shares and views of our own recent posts. Use the outliers for themes and hooks, and our own numbers to do more of what works for us (and less of what doesn't).
- **Albanian pages in the watchlist** (e.g. millionaire_albania) show what works with our own audience. When one of their posts is an outlier, weigh it above the foreign pages. Take the theme or the emotion, never their format, look or wording.
- We stay ourselves: practical business, AI and side hustles from Albania, honest and specific. No "millionaire lifestyle" tone, no reposted viral videos, no political figures.
- If today's file is missing, use the most recent one, or carry on without it.

## Tweets (the main image format)
**From 2026-11-14 there is one tweet a day, at 15:00** (`p2`), plus the 12:00 side hustle tweet on Mon, Tue, Wed, Thu and Sat. **Tweets are published on TikTok only, never on Instagram, and family / personal tweets are stopped (Mario, 2026-11-20).** The 15:00 tweet is money / work with a concrete number every day, 3–4 days a week as a worker's right from the Kodi i Punës with the step to take (2026-11-25, see the slot table); the 09:00 mindset tweet is retired. It follows the Added value rules too: a number, a scene or a line someone can use.

**Side hustle tweet, 12:00 on Mon, Tue, Wed, Thu and Sat (`p1`, from 2026-11-21; 5 days from 2026-11-23).** Built like our biggest post (17 Nov, 59 511 views, 611 shares, 13 comments):
"Di anglisht dhe mbrëmjet i ke të lira?\n\nNë Fiverr, përkthimet në shqip janë rreth 400 shërbime, shumica nga 5 dollarë.\n\nRegjistrimet me zë në shqip nisin nga 10 deri 60. Zgjidh vendin ku hyjnë më pak."
- Line 1: a question about a **skill the viewer already has** + their free time ("Di italisht…", "Di greqisht…", "Shkruan shqip pa gabime…", "Di Canva…"). It names the person to send it to.
- Line 2: the real platform and its real numbers, checked that day (how many sellers, the usual starting price). Line 3: one smart move a beginner would not think of (the less crowded category, the price to start with, what to put in the first offer).
- Never income promises; prices are what clients pay for one job, from the platform itself, with the link in `"sources"`. Caption: when you checked it, the one step to do first, "Dërgoja dikujt që…".
- One series follow-up of the 17 Nov winner per week (another language, the gig title and first offer, the first review); never the same platform + skill twice in a week.
- **The skill must be one most Albanians have (2026-11-25; 2026-11-28: languages first):** English, Italian, writing Albanian without mistakes, Canva; at least 2 of the 5 a week on a widely spoken language (Greek is untested: worth one try). The phone camera / UGC idea (25 Nov, 630 views, "150–200 $ për video" for brands felt far from the viewer) is dropped for now. Italian made 16 763 views / 119 shares / 41 comments; German 901 and Excel 1 055 (narrow groups, and German gave the price per word in cents). Give the price of **one job** in dollars or lekë, never a per-word rate in cents.
- With 5 side hustle tweets a week, rotate the skill (a language, Canva, Excel, writing CVs, voice-over, the phone camera, tutoring) and the platform (Fiverr, Upwork, Preply and similar, local Facebook groups), each with its numbers checked that day on the platform itself. At most 2 of the 5 on Fiverr.

Owner's decision (2026-11-13): tweets get priority. They are our strongest image format, especially on TikTok (family tweets reached ~900–1 400 views while quotes and book carousels stayed far behind). All three image slots are tweets by default, each with a different job:
- **09:00, mindset:** discipline and habits, but never a generic poster line. Turn the idea into something concrete: a time, a habit, a scene ("Në 07:00 të gjithë kanë plane. Në 07:05 kanë telefonin në dorë.").
- **15:00, money / work / side hustle:** a number, a price in lekë or euro, a small calculation, or a realistic side hustle detail (tool cost, time a job takes, what a beginner charges). Examples of the tone: "Telefoni 1.200€. Paga 800€. E ndamë në 24 këste dhe e quajtëm 'të lirë'." / "Një CV me Canva është 20 minuta punë. Plot njerëz paguajnë për të. Askush s'e quan biznes, derisa e bën dikush." Prices must be realistic and checkable; never income promises.
- ~~22:00, personal~~: stopped (Mario, 2026-11-20). No family / parents / "babai, mamaja" tweets.

How to write them:
- **Concrete beats inspirational.** A detail, a number or a scene in every tweet. If it could hang on any motivational poster, rewrite it.
- **2–4 short lines with a turn:** set-up, then the twist or the truth in the last line. Max ~35 words. Line breaks (`\n\n`) between the parts.
- Write like a real person talking (first or second person is fine), in everyday Albanian. A first-person line must be a relatable, general experience, never an invented specific fact about a real person or a fake "true story".
- Make it sendable: would someone forward it with "kjo je ti" or "e pe këtë?"
- `photo_query`: a calm, literal background that fits (a person from behind, the place, the object); never a close-up face.
- Don't repeat a theme or a number used in the last 60 days (topics_log).

## Story carousels (`"style": "story"`): paused since 2026-11-14, not in the daily mix
Approved by Mario on 2026-11-13 after the competitor analysis: in our niche, story carousels about real people are the format that most often blows up (e.g. Entrepreneur's founder stories). Ours: a true success or failure story of a known person or company, told so the reader can't stop swiping.
- **The cover is a clickbait-style hook, but true.** A name or a "who" + a surprising number, age, year or contrast, and an open loop: the cover raises a question it does not answer. Example: title "Në 1994 la një punë shumë të paguar në Wall Street për të shitur libra në një garazh", subtitle "Shefi i tha: mendoje edhe 48 orë." (Bezos). The cover never says "rrëshqit", "swipe", "vazhdo" or "lexo deri në fund": the hook itself must pull the reader to the next slide.
- **Every slide ends with a reason to see the next one:** a half-revealed fact, a "por…" twist, a number that doesn't add up yet, a question the next slide answers. Reveal the story step by step and keep the biggest surprise for the last story slide.
- **5–7 story slides** (`title` 1–4 words + `body` max ~35 words), then the last one: the lesson for us, in Albanian context (rroga, biznesi i vogël, side hustle). The "Ruaje" slide is added automatically.
- Facts, names, years and numbers must be checked; when unsure, leave it out. Our own words, never copied from another page. Don't repeat a person or company used in the last 60 days (topics_log), including in Reels.
- `photo_query`: the place, an object or a silhouette that fits the story (no real people's faces). Caption: 2–4 lines and the usual hashtags.

## Quote bank
`data/quote_bank.json` holds quotes believed to be genuinely in the named book, with their Goodreads likes (popularity), topic tags, and a `banned` list of famous fake quotes. For quote posts:
- Prefer a quote from the bank whose tags match today's trend themes; among those, prefer higher `likes` and quotes not used in the last 60 days. After posting, set its `"used": "DATE"`.
- `"paraphrase": true` quotes are popular wordings of a translation: present them as "sipas Mark Aurelit" with the book name, not as an exact quotation.
- A new quote can be added to the bank only if you can name the book (and ideally the chapter/letter) it comes from; never use anything on the banned list.
- Instagram signal so far: short, sharp business lines (≤ 15 words) beat long quotes. Prefer short quotes, or cut to the strongest sentence.

## Book posts ("mësime nga libri")
- At most once a week (tweets come first). Format: `story` carousel. Cover: kicker "Mësime nga librat", title "N mësime nga \"<Book>\" …", subtitle with author and year. Then 4–6 lessons, one per slide, then the automatic save/follow slide.
- Books that fit the page: Rich Dad Poor Dad, The 48 Laws of Power (also as a weekly series "Ligji 1, 2, 3…"), Atomic Habits, The Psychology of Money, Think and Grow Rich, The Richest Man in Babylon, Can't Hurt Me, Meditations, The Almanack of Naval Ravikant, Deep Work.
- **Only ideas that are really in the book.** Write lessons in our own words, with Albanian examples (këste, qira, paga, dyqan). At most one short direct quote per post, clearly attributed. Never reproduce passages, chapter text or lists word for word.
- If you're not sure an idea or quote is in the book, leave it out. Many popular "book quotes" online are fake.
- Caption ends with the source line: 📖 "<Book>", <Author> (<year>). Mësimet janë përmbledhje me fjalët tona.
- Track book posts in topics_log ("book: <title>") and don't repeat a book within 30 days (a numbered series counts as one book continuing).

## Hard rules
- **No get-rich-quick claims.** No income promises, no "make €X from home", no specific investment advice, no crypto tips.
- **Quotes must be real and attributed correctly.** Only use a quote when you can name the work it comes from. Misattributed internet quotes are banned.
- **Facts must be true.** Dates, numbers and stories about real people get checked. When unsure, leave it out.
- **No real people's photos.** Photos come from Pixabay by search query only: places, objects, silhouettes, statues, nature.
- **Original wording.** Never copy captions or posts from other pages.

## Writing each post
- Hook in the first line. The first line is what stops the scroll.
- Captions: 2–5 short lines, a question or a call to action ("Ruaje", "Dërgoja dikujt që…"), then 3–5 hashtags, always including #suksesishqip.
- Story slides: cover = `kicker` + `title` + `subtitle`; each next slide = `title` (1–3 words) + `body` (max ~35 words). A final "Ruaje këtë postim" slide is added automatically.
- `photo_query` in English, concrete and moody: "man walking alone city night", "ancient statue dark", "desk laptop night lamp". Avoid faces in close-up.

## Queue file format (`queue/YYYY-MM-DD.json`)
```json
{
  "date": "2026-11-08",
  "posts": [
    {"id": "p1", "style": "statement", "time": "10:40", "photo_query": "...",
     "slides": [{"text": "...", "highlight": "..."}], "caption": "..."},
    {"id": "p2", "style": "story", "time": "15:20", "photo_query": "...",
     "slides": [{"kicker": "...", "title": "...", "subtitle": "..."}, {"title": "...", "body": "..."}],
     "caption": "..."},
    {"id": "p3", "style": "quote", "time": "20:10", "photo_query": "...",
     "slides": [{"quote": "...", "author": "...", "source": "..."}], "caption": "..."}
  ]
}
```
`tweet` posts use `"slides": [{"text": "..."}]`.

## Hype Reels (`"engine": "hype"`): the look for EVERY Reel
Owner's decision (2026-11-13): all Reels use this look. Pure black, electric yellow, white and hard red, bold uppercase text, a hard cut with a zoom punch on every beat, karaoke captions timed on Riko's voice, a low hit when the key visual lands. Riko speaks with energy (an excited storyteller style is set automatically). Our own look: never copy another page's design.
```json
{"id": "p4", "style": "reel", "engine": "hype", "time": "18:00", "voice": "gemini:Riko", "music": "mood:cinematic",
 "beats": [
  {"type": "hook", "kicker": "Netflix ishte në shitje", "big": "$50.000.000", "sub": "vetëm 50 milionë", "stamp": "HA HA HA", "at": "qeshi",
   "text": "Netflix-i kushtonte vetëm 50 milionë dollarë, dhe Blockbuster-i qeshi me të.",
   "say": "Netflix-i kushtonte vetëm pesëdhjetë milionë dollarë, dhe Blockbuster-i qeshi me të!"},
  {"type": "icons", "kicker": "Viti 2000", "title": "Blockbuster", "icon": "shop", "n": 40, "label": "Mijëra dyqane", "at": "kishte",
   "text": "Ishte viti 2000 dhe Blockbuster-i kishte mijëra dyqane filmash.", "say": "Ishte viti dymijë, dhe Blockbuster-i kishte mijëra dyqane filmash."},
  {"type": "chat", "kicker": "Shefi i Blockbuster-it:", "reply": "JO.", "alarm": true, "at": "jo",
   "text": "Shefi i tyre mezi e mbajti të qeshurën dhe tha jo.", "say": "Shefi i tyre mezi e mbajti të qeshurën, dhe tha: jo!"},
  {"type": "year", "kicker": "10 vjet më vonë", "from_year": 2000, "to_year": 2010, "stamp": "Falimentoi", "at": "falimentoi", "figure": "store",
   "text": "Dhjetë vjet më vonë, Blockbuster-i falimentoi."},
  {"type": "bars", "kicker": "Netflix sot", "left": {"label": "$50 milionë", "sub": "2000"}, "right": {"label": "Qindra miliarda $", "sub": "sot"}, "at": "qindra",
   "text": "Netflix-i sot vlen qindra miliarda dollarë."},
  {"type": "text", "title": "Ideja që sot duket qesharake", "highlight": "mund të jetë Netflix-i i nesërm.", "at": "mund", "figure": "bulb",
   "text": "Ideja që sot duket qesharake mund të jetë Netflix-i i nesërm."}],
 "caption": "..."}
```
**Look (Mario approved the test Reel on 2026-11-14): Grafit + mint.** This replaces the black/yellow/red description above. Every Reel renders on a neutral graphite background with warm off-white text, a mint accent, coral for failure moments, soft shadows and a glow on the one key element. Full rules in `BRAND.md`; how a Reel is built beat by beat in `STYLE_GUIDE.md`; read both before writing a Reel. Nothing to set in the queue (it is the default; `"look": "classic"` brings the old look back). `bg` "yellow" now renders on graphite and `bg` "red" / alarms as a dark coral-tinted scene, so do not rely on a coloured background to carry a beat.

**What makes a strong Hype Reel**
- **Value first (see Added value).** The viewer must leave with one thing to use; the last beat is an action for today. A `list` beat is the natural place for the 2–3 steps.
- **The hook is everything.** Beat 1 is a shocking, specific, true line with a number or a contrast, max ~12 words, and its `big` is the first frame (it is the cover on TikTok): a number (`$50.000.000`, `109.500 lekë`) or 1–4 words. Never a generic opener.
- Kinds of Reel, mix them through the week: (**stories** of a famous company or person are paused since 2026-11-19, see Daily mix) **numbers** (a money calculation from Albanian life: këste, kafe, qira, telefon, rroga), and **situations** (a scene people recognise: a chat with the boss, mum, the bank; "POV: merr rrogën më 1"). Side hustle and AI Reels use numbers too: time, tool cost, number of steps, price of one job. Never income promises.
- **5–7 beats, 20–30 s**, one sentence per beat (no full stop in the middle), ~55–70 spoken words. Write to be heard: punchy, with a turn at the end (the lesson, or a question to the viewer).
- `text` is the caption shown word by word (digits are fine); `say` is what Riko reads when the text has numbers, years or symbols (write them in words). Use `!` where the line should land with energy.

**Illustrations (Mario approved on 2026-11-13: every Reel looks like this).** Reels have no photos, so the scenes are carried by bold drawn figures, a moving background and a progress bar at the top (both automatic). Put real effort into every scene so it is as attractive as possible:
- Give most beats a `figure` that shows the sentence: keypad, smartphone, crown, chart_down, chart_up, money, rocket, bulb, trophy, robot (AI), laptop, store, piggy (saving), clock, people, house, car. On `hook` it sits under the number, on `text` under the payoff, on `year` with a `stamp` it falls when the stamp lands (e.g. a crown falling at "falimentoi"), on `checks` each row can have its own `figure`.
- A percentage hook gets `"donut": 49` (the number sits inside a ring that fills up).
- `versus`: two sides facing each other with a red VS badge: `left` and `right` each `{label, sub, figure}`; the right side lands at `at`. Great for before/after, old/new, Nokia vs iPhone, rroga vs kësti.
- Mix the scene types so every 3–4 seconds something new moves on screen; never two plain text scenes in a row.

**Sound and pace (automatic, approved 2026-11-13).** Every movement has its own sound (pop when a figure or item appears, ticks while numbers and years roll, a cash sound for money, a short riser before a reveal, a drop when something falls), on top of the whoosh and the hit. Riko runs 7% faster on every Reel. The video ends about one second after the last word, so a replay starts quickly.

**Loop endings (approved 2026-11-13).** When it reads naturally, write the last beat so it flows straight back into the hook, so people watch it twice without noticing. Example: hook "Nokia kishte gati gjysmën e smartfonëve në botë." … last beat "Dhe gjithçka nisi në vitin kur…" (then the hook plays again). Rules: the last beat must first work on its own as a strong ending; read the last beat and the hook aloud one after the other: if the join sounds forced, don't force a loop. Never sacrifice the payoff for the loop.

**Two-part stories (approved 2026-11-13; paused since 2026-11-19 with the foreign stories, kept here for when they come back), 1–2 times a week in the 18:00 slot (ids from 2026-11-14: part 1 = `p3` at 18:00, part 2 = `p4` at 18:05, replacing the 21:00 Reel).** Only for a story strong enough to carry ~50 s (a gripping success or failure with a real twist). Both parts are published back to back: part 1 at 18:00 (`p4`) and part 2 at 18:05 (`p6`), so someone who sees part 1 goes to the profile and finds part 2 right on top.
- Part 1: kicker of the hook starts with "Pjesa 1", 5–6 beats, ends at the moment of highest tension (the decision, the "jo", the night before the crash), last beat a `text` with the cliffhanger as `title` and `highlight` "Pjesa 2 në profil". Caption starts with "Pjesa 1/2" and says part 2 is on the profile.
- Part 2: kicker "Pjesa 2"; its hook must also work for someone who never saw part 1 (one strong line that sums up the setup and promises the payoff), then the twist and the lesson. Caption starts with "Pjesa 2/2".
- Each part is a full Reel (20–30 s, hype look, figures, voice-sync check). Facts checked as always. Log both parts in topics_log.

**Beat types** (pick what shows the sentence; don't repeat the same type twice in a row):
- `hook`: `big` (number or short phrase), `kicker`, `sub`, optional `stamp` (e.g. "HA HA HA", "GABIM") that slams in at the word in `at`. Yellow background.
- `count`: `value` counts up when `at` is said; `prefix`/`suffix` (€, $, " lekë", "/muaj"), `label`, `kicker`.
- `icons`: grid of `n` icons (max 40) filling in from `at`; `icon` = shop, person, coin, house, car, phone, laptop, bag, clock; `title`, `label`.
- `chat`: a speech bubble with typing dots, then `reply` slams in at `at` ("JO.", "Mund të rrish pak më vonë sot?"); `alarm: true` turns the screen red and shakes it.
- `year`: flip-clock from `from_year` to `to_year`; optional `stamp` (screen turns red) at `at`.
- `bars`: a tiny bar vs a giant bar (`left`/`right` each with `label`, `sub`) for before/now contrasts.
- `list`: `title` + up to 3–4 numbered `items` (max ~4 words each), each appearing when its first word is said (start each item with a word that is in `text`).
- `checks`: up to 3 `rows` `{label, ok}` with ✓ / ✕ (e.g. Ideja ✓, Frika ✕).
- `text`: the payoff, `title` + `highlight` (red, slams in at `at`); last beat shows @suksesishqip.
- Optional on any beat: `bg` ("yellow", "black", "red"), `keys` (caption words shown in yellow; default: words with digits). `at` is a word from that beat's `text` (the visual lands when Riko says it).
- `music`: `mood:cinematic` (default) or `mood:dark`. No `video_query`: this look has no footage.

**Review** (one `frame-NN.jpg` per beat, near its end): the big text and captions fit and aren't cut off, the visual matches the sentence, numbers and names are right, the first frame works as a cover. The voice/caption sync check applies as for every Reel: beat changes are the hard cuts (`reel.shots[].start` in the manifest), each must sit in a speech pause, and the last word must be complete before the video ends.

## Older Reel looks (retired, only as a technical fallback)
If a Hype Reel keeps failing for a technical reason, it may be rewritten as a footage Reel (below). Animated and Stickman Reels are no longer used.

## Footage Reels (`"style": "reel"` without engine)
Before 2026-11-13 there were three looks: **footage Reels** (real clips, a cut on every beat, zoom, whoosh), **animated Reels** (`"engine": "motion"`, see below) and **Stickman Reels** (`"engine": "stickman"`, see below). The slot table gives defaults, but you have freedom: pick whichever look serves the idea best (footage for stories, mindset and money truths; animation for tools, steps, numbers and comparisons), and vary within it (music mood, beat types, pacing) so the feed doesn't feel repetitive.
```json
{"id": "p2", "style": "reel", "time": "12:00",
 "video_query": "man driving car at night city lights",
 "voice": "gemini:Riko", "music": "mood:cinematic",
 "beats": [{"text": "HOOK", "video_query": "..."}, {"text": "...", "video_query": "..."},
           {"text": "...", "highlight": "PAYOFF", "video_query": "..."}],
 "caption": "..."}
```
- **Every beat gets its own footage** (`video_query` per beat, English, literal: what that sentence shows). The Reel cuts on every beat, beats longer than ~4 s get a second shot from the same search, every shot opens with a quick zoom punch and then slowly pushes in or pulls out, text slides in, and a whoosh marks each cut (a low hit when the gold payoff lands). The post-level `video_query` is the fallback for beats without one.
- Review **every** `frame-NN.jpg` (one per shot; `manifest.json` → `reel.shots` says which beat each belongs to). When re-rendering, lock the shots that passed with `"video_ids": [...]` (one id per shot, in order, from `reel.video_ids`; use `""` for a shot to re-pick) and change only the failing beat's `video_query`.
- **3–5 beats.** Beat 1 is the hook: max ~12 words, a surprising, specific claim that makes someone think of a person they know. Other beats: max ~18 words. The last beat lands the payoff in `highlight` (gold), max ~6 words.
- The voice is **Riko** (Gemini TTS, the owner's choice; Anila is only an automatic fallback). Riko reads every beat while it's on screen. For a more human delivery, a beat's `say` may include one light expression tag where it fits naturally, e.g. `<breath>` before a hook or `<laugh>` after an ironic line (max 1–2 per Reel, never in serious or sad posts). Tags are only spoken, never shown; the Reel's length follows the voice (aim 12–25 s). Write beats to be **heard** as well as read: natural spoken Albanian, no lists of symbols, numbers written so they read well aloud.
- `video_query`: concrete, literal, moving footage (a person doing the thing, the place). No visible brand names or logos, no close-up faces. If no footage fits after 3 searches, `"video_query": "none"` on the post gives a dark moving background: never drop a Reel over footage.
- `music`: `mood:cinematic`, `mood:piano` (emotional), `mood:dark` (stoic, serious), `mood:lofi` (tips, business how-to), `mood:uplifting` (success stories). Tracks live in `fabrika/music/` (see tracks.json).
- Each shot's frame: text readable and not cut off, footage fits the sentence, no logos, no black frames. The video itself is `reel.mp4`.
- Caption: same rules as posts, and always a send/comment prompt.

## Animated Reels (`"engine": "motion"`)
For AI tools, side hustles and how-tos (things stock footage can't show: tools, steps, prices, before/after), the 12:00 Reel can be an animated Reel instead of footage, **2–3 times a week**. Same voice, music (use `mood:lofi` or `mood:uplifting`), sound effects and review. Give the post a `video_query` and each beat its own `video_query` (literal, what the sentence is about): that footage plays blurred and darkened behind the animation and changes on every beat. Without footage the background is animated gold light and particles.
```json
{"id": "p2", "style": "reel", "engine": "motion", "time": "12:00", "voice": "gemini:Riko", "music": "mood:lofi",
 "video_query": "cafe interior coffee",
 "beats": [
  {"type": "hook", "text": "HOOK (max ~12 words)", "video_query": "barista making coffee cafe"},
  {"type": "list", "title": "Të duhen vetëm:", "items": ["...", "...", "..."], "say": "what the voice says"},
  {"type": "steps", "title": "Si fillon:", "items": ["...", "...", "..."], "say": "..."},
  {"type": "number", "value": 15, "from_value": 0, "prefix": "", "suffix": " min", "label": "...", "say": "..."},
  {"type": "compare", "left": {"label": "...", "items": ["...", "..."]}, "right": {"label": "...", "items": ["...", "..."]}, "say": "..."},
  {"type": "text", "text": "...", "highlight": "PAYOFF"}
 ],
 "caption": "..."}
```
- 4–5 beats, pick the types that fit the idea (not all of them). Items: 2–3 per list/steps, max ~4 words each. Compare: 2 items per side.
- `say` is what the voice reads for list/steps/number/compare beats. Say each item using its first word, so it appears on screen exactly when spoken. Keep the whole Reel to **~50 spoken words (25–30 s)**.
- Numbers must be true and realistic (time, cost of a tool, number of steps), **never income promises**.
- Review: one frame per beat (`frame-NN.jpg`), check text fits and nothing overlaps.

## Stickman Reels (`"engine": "stickman"`)
A third look, approved by the owner: a minimalist white line-art stickman on a dark grey background acts out each sentence, captions appear word by word in the middle with the key words in **red**. Calm, a little melancholic, very relatable. Best for "your life right now vs what it could be" stories: the 9–5 loop, scrolling instead of building, procrastination, habits, saving, starting something on the side. Not for tools or step lists (use the animated Reel) or real people's stories (use footage).
- Use it **2–3 times a week**, usually in the 18:00 slot (it may replace the 12:00 animated Reel when the idea fits better). Never two stickman Reels on the same day, and not on two days in a row. Alternate with footage and animated Reels so the feed stays varied; once `own_posts` has numbers, use more of whichever look performs.
```json
{"id": "p4", "style": "reel", "engine": "stickman", "time": "18:00", "voice": "gemini:Riko", "music": "mood:piano",
 "beats": [
  {"scene": "wake", "clock": "06:30", "text": "Zgjohesh në 06:30.", "red": "06:30", "say": "Zgjohesh në gjashtë e tridhjetë."},
  {"scene": "desk", "text": "Tetë orë për ëndrrën e dikujt tjetër.", "red": "dikujt tjetër"},
  {"scene": "phone", "text": "Në mbrëmje, dy orë në telefon.", "red": "dy orë"},
  {"scene": "laptop", "text": "Ato dy orë mund të ishin biznesi yt.", "red": "biznesi yt"},
  {"scene": "face", "text": "Fillo sonte. Edhe pak.", "red": "sonte"}],
 "caption": "..."}
```
- **5–8 beats**, one short sentence each (max ~10 words), written as a story in the second person ("ti"). The whole Reel: ~45–60 spoken words (20–30 s). The last beat is the turn: what the viewer can do differently, usually with `scene: "face"` (the stickman turns to the camera).
- `red`: 1–3 words that appear exactly in that beat's `text` (the emotional or key word). Every beat has one.
- `scene` per beat, pick what the sentence shows: `wake` (bed, sits up; add `"clock": "HH:MM"` for a big red time), `commute` (walks to work with a briefcase), `desk` (office desk, clock spinning), `home` (comes home to an empty room), `stress` (hand on head, clock spinning), `phone` (on the couch scrolling at night), `laptop` (working on a laptop at night: the side hustle), `walk` (walking down a street), `run` (running: speed, competition), `stairs` (climbing steps to a red flag: progress), `money` (coins stacking up: saving), `think` (hand on chin, red "?"), `face` (turns to the camera with a red glow: the payoff). Don't use the same scene twice in a row.
- Voice: Riko, same as other Reels. Use `say` when the text has numbers or times that should be read out in words. Music: `mood:piano` (default) or `mood:dark`. No whooshes (set automatically).
- Review: one `frame-NN.jpg` per beat. Check the caption fits (max 3 lines), the red word is the right one, and the scene matches the sentence.

## Buffer free plan
Max 10 scheduled posts per channel at a time. Schedule only the current day (4 posts), never days ahead.

## Quality gate (every run)
1. `python fabrika/spellcheck.py queue/<date>.json` must pass. Add real proper names to `fabrika/dict/allowlist.txt`, never a misspelling.
2. After the Render action, open every image in `out/<date>/`: text readable, nothing cut off, photo fits the message, no awkward or inappropriate photo.
3. **Never drop a post because of its photo.** Try up to 3 photo searches (each one concrete and literal: a person doing the thing, the place, the object). If none fits, set `"photo_query": "none"` and the post renders on a plain dark background, which always works. A post is dropped only if its text or facts are wrong and can't be fixed.
4. When re-rendering, **lock every photo that passed** by adding `"photo_id": "<pixabay_id from manifest>"` to that post, and only change `photo_query` on the posts that failed. Otherwise every photo gets re-picked.
5. Approve only posts that pass: write `approved/<date>.json` with `{"date": "...", "approve": ["p1", ...]}`. A failed post can be fixed (edit the queue, re-render) or dropped.
