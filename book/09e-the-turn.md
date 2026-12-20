# Where the page turns

If you are going to divide the work of formalising the Talmud by pages, I have a small request. Give the person doing the back of the leaf the last five words on the front.

## A man in a hurry

In Bava Kamma two people collide. One is running. Is the other running too? We are told of a concession by Issi to the man who runs at twilight on Friday. He has permission to run. What is the great hurry?

At [32a:20–22](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/IssisConcessionAtFridayTwilight.lean) I made three lists of words. In the first we have the contrast with an ordinary day. The second gives the concession and asks what permission is meant. Here is the third in its entirety.

> כדר' חנינא דאמר ר' חנינא

As with Rabbi Ḥanina, for Rabbi Ḥanina said …

Turn over.

> בואו ונצא

Come, let us go out. They are going to meet the bride, the queen. An alternative wording names the Sabbath. A little further on, Rabbi Yannai wraps himself up and addresses the bride twice.

The first file registers two results against the three paragraphs together. I assumed at least one runner and wrote the exemption as `both || twilight`. If both are running, the concession changes nothing. In the mixed case it changes the outcome. Those are all the possibilities under the assumption. You can look for the name of Ḥanina in the propositions on that side of the leaf. You cannot yet find what he said.

The [file for 32b:1](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/GreetingTheBrideAtTwilight.lean) imports the first one. I joined the five words to the new paragraph and asked for a very short piece.

```lean
(joined.drop 4).take 3 = ["חנינא","בואו","ונצא"]
```

One word on the front, two on the back. I can now attach the plural invitation to the report we left hanging, compare the two greetings by removing שבת from the longer one, and distinguish Yannai’s *come*, in the singular, repeated twice. It is Yannai whose key appears in the second pair of results. You would have a difficult time reconstructing the conversation from either file’s list of people alone.

This is how I came to depend on three ways into a page. The citation will take you to the discussion. The index will take you to the person we have put into a proposition. Sometimes the best way in is to start at the very last word of the previous page.

## The last blank

How did we know when to stop? We had to make a list of all the places we could have missed before counting anything we had done.

We used the paragraph divisions in the [source files](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/index/README.md) for Wikisource on the Babylonian side and Heinrich Guggenheimer’s edition on the Jerusalem side. For Jerusalem Niddah 4:2 through 4:7 we specified six sections of the Venice edition, one paragraph apiece. Those six addresses belong in the denominator. A reference to Niddah 4:4 alone earns us nothing in the paragraph count, even though it has only one paragraph. We asked for numbers.

Take the numbered references for a tractate. Open each range, including both ends, walking across the turn of a leaf if necessary. Cross off every address encountered. Only the first stroke on an address counts. Subtract the result from the list we began with. The remaining places gave me work for the next round. When a queue came back empty I still wanted to know whether the list it had started with was complete.

The arithmetic of a day’s work looked quite implausible when I went back over it. Here is a [recount from the actual files](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/talmud-history.json), applying the 1.0 divisions to earlier registers. The dates are in December 2026, Pacific time. The last column counts different keys in the register’s lists of people.

| Register | Results | Paragraphs | Keys |
| --- | ---: | ---: | ---: |
| 12th, first | 402 | 211 | 77 |
| 12th, last | 6,904 | 4,263 | 1,073 |
| 13th, last | 58,608 | 48,908 | 1,651 |
| 14th, last | 78,766 | 68,731 | 1,826 |
| 16th, last | 92,206 | 79,505 | 1,977 |
| 19th, morning | 103,983 | 89,566 | 2,574 |
| 19th, round 111 | 108,090 | 94,045 | 2,806 |
| 19th, release | 108,090 | 94,045 | 2,805 |

I used programmes to write programmes. In the later rounds I would give a little Python routine a name for the study, the addresses, fragments that located the speakers and the arguments I wanted Lean to check. It could fetch the complete paragraphs, do the counting, put the quotations in place, fill out familiar forms of proof and write a corresponding entry for the reader. It was extraordinarily good at repeating a decision. Remember the two successful proofs for the wrong bar Ulla.

The last round added 1,521 files to the register. Seventy-nine of them, with 170 results, dealt exclusively with paragraphs we had reached already. The second visit to the pool was one.

On 19 December, at 6.55 in the evening in California, [round 111](https://github.com/firstpair/verifiedtalmud/commit/c99ee96bdec3de886529b024d1de3f8e80ce359a) brought in another 4,479 paragraphs. Just over six minutes later came the [commit for 1.0](https://github.com/firstpair/verifiedtalmud/commit/9ff67c7907c670927e0779bbe252638bd9e3b797). There were 81,793 addresses on the Babylonian side and 12,252 on the Jerusalem side. For the first time we could start from a numbered paragraph anywhere in these 76 tractates and get back to a registered result.

I can tell you what was hardest for me. On a large job I liked seeing the number of missing paragraphs fall. I could get exactly the same satisfaction whether the last paragraph we had reached was a whole argument or the five words at the bottom of 32a. I had to go back and ask a question the counter would never ask. Where is the rest of what this man said?

## The last man out

Did you notice that the number of keys went down by one in those last six minutes?

I compared every list of people before and after. One list changed. In [Jerusalem Sotah 2:5:8](https://www.sefaria.org/Jerusalem_Talmud_Sotah.2.5.8) a precedent involving Korkemit is reported before שמעיה and Avtalyon. We had linked the first of them to the biblical Shemaiah. His neighbour tells us what to do. Put him with Avtalyon and he is Shemaya the Teacher. Both headings have exactly the same Hebrew.

The Teacher already had a place among the keys used in the register. The biblical man lost his only link there. He kept his directory entry. You can still find him receiving the word of the Lord in [Jerusalem Taanit 2:1:8](https://www.sefaria.org/Jerusalem_Talmud_Taanit.2.1.8). And in [Gittin 55b](https://www.sefaria.org/Gittin.55b?lang=bi), when the host speaks to his attendant and asks him to fetch Kamtza, those letters with a prefixed *lamed* give us neither man.

I checked [the theorem](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/RepeatInquiry.lean) too. The people named in it are Nehemiah and Rabbi Akiva. The last repair belonged wholly to the editor of the index.

## Two ways of being whole

I made one more count for this book. Our index records the beginning and end of each of the 66,391 Hebrew and Aramaic lists checked against the text. I laid those intervals along each paragraph, counting a position only once if several lists included it. Then I laid the result beside the table of citations.

| Numbered citation | All words | Some | None |
| --- | ---: | ---: | ---: |
| On its own | 18,206 | 178 | 10,407 |
| Only in ranges | 42,927 | 110 | 22,217 |
| Both rows | 61,133 | 288 | 32,624 |

The last column means that we have no indexed list of words there. A file can still contain a substantial argument. The first column means that we could recover all the word positions from the indexed excerpts. A file may make a very modest observation about those words. Across the two collections the lists occupy 1,473,481 different positions out of 2,669,821, under our rules for stripping markup and separating words.

One figure in [the calculation](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/excerpts.json) gave me a surprise. There were 61,132 paragraphs for which a single list contained every word. I had just counted 61,133.

The odd one out was [Jerusalem Yevamot 10:7:8](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/AhazHaranCaleb.lean). The first sixteen words carry the chain of reporting and introduce a teaching. The last twenty give three remarkable ages and a qualification. We had preserved the chain in a list called `frame` and the rest in one called `words`. The two meet without losing a syllable.

Ahaz nine, Haran six, Caleb ten. The report about Caleb depends on accepting that Caleb son of Hezron and Caleb son of Jephunneh are the same man. In the directory we have kept two entries. In the theorem I can ask about *any* entry. Will the figure I can return for it change if I accept the identification? We proved an answer in both directions. It changes exactly for the two Caleb entries. Withdraw the identification and for each of them the answer goes from ten to no figure supplied. The other answers stand.

Of all the paragraphs in two Talmuds I had found the one for which it took two parts to make a whole. It ends with the question of making one man out of two.

## A neighbour on the shelf

There is a special danger in the word *first*. I went looking for another Talmud in Lean. I found one.

[Bernard Aceituno’s Lean Talmud](https://github.com/baceituno/lean-talmud/tree/0de9d47a1ff420f051ff4a0fbb1666dbf3eb0d9d) already covered all 37 tractates of the Babylonian Talmud in the revision I examined, dated 16 December. I could compare our address books. I extracted his count for each side of each leaf and set it against ours. [All 5,349 nonempty sides agreed](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/folios.json). Try the peculiar stretch in [Nazir](https://github.com/baceituno/lean-talmud/blob/0de9d47a1ff420f051ff4a0fbb1666dbf3eb0d9d/Talmud/Bavli/Nazir.lean). Two paragraphs on 33a, none entered for 33b, ten on 34a. This gives us a place to begin comparing the projects. It tells us nothing yet about agreement word for word.

There is older company too. The [Talmudic Logic Project](https://link.springer.com/article/10.1007/s11787-019-00228-y) dates its work from 2008. Researchers had already used aligned Aramaic and English to [trace relationships between rabbis](https://dh-abstracts.library.virginia.edu/works/10129).

Here is the claim I am prepared to make. To my knowledge ours is the first formalisation to bring **both** Talmuds together in Lean with a result in reach of every numbered paragraph of the editions we used, a bilingual index of 3,300 entries, and a checked AnTT translation of every one of the 108,090 registered results, including the separate Mishnah results. I would be very glad to compare notes with anyone who got there before us. Whole in that sentence leaves room for a lifetime of further work on what the passages mean.

## Back to the lid

I have one last piece of business with the conversion worker. When we wrote [the first version of the calculation in Pesachim](https://github.com/firstpair/verifiedtalmud/blob/9ff67c7907c670927e0779bbe252638bd9e3b797/VerifiedTalmud/WorldAsALidForGehenna.lean), we took the sixtieths to compare areas. Egypt was four hundred by four hundred. For the next region we multiplied that area by sixty. Try multiplying each side by sixty instead and you will have a different world almost at once. We had made the choice before anyone tried to translate the proof.

For the arithmetic that followed, I had left my colleague a single word.

```lean
decide
```

The Hebrew, the choice of area and the two claims all survived the journey. What had to go was the idea of asking the checker to do all that arithmetic in one go.
