# The two lions

A file arrived with the name of Judith on it. We opened it and found two ships and a dog.

We were working through the extra selection for the Bible. As soon as a parcel of proofs passed both checks we could ask the little question a machinist might ask about a bin of parts. Which is the smallest in here? Which is the largest?

We measured the length of each answer when the checker prints the statement of the theorem and the definitions behind it. Fifty such reports came in this parcel. The smallest took 1,218,492 bytes. The largest took 858,493,032. We went to look at the two ends of the scale.

## Two ships of Alexandria

We left Paul in [the last night of the voyage](08c-soundings.md#the-boat-they-let-go), aboard a ship of Alexandria. The ship breaks up. A little later he boards a ship of Alexandria.

A reader receives some assistance here from the condition of the first vessel.

A concordance editor has to supply the assistance. The two entries have the same home port. Both ships carry Paul. If you look up those two facts you have made a remarkably good case for coalescing the entries. Now ask for the name of the ship on which he continued his journey after the wreck.

The [little theorem about the ships](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Concordance.lean#L272) checks the home port of the wrecked ship, its link to the next vessel, and the inequality of the two keys. Look in the [cards themselves](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Concordance/Names/S.lean#L605) for the home port of the second. There is also a third ship on the page. Paul had begun the voyage in that one.

In [another proof](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/ActsReadings.lean#L97) five ways of writing the sign of the second Alexandrian ship, including *Castors* and *Диоскуры*, all lead to the same entry. The editor has done two quite contrary things in the space of a few verses. Give the two ships that sound alike separate addresses. Send five names that sound different to the same address.

Here, then, was the small end of our scale. We had to make an editorial judgement about the identity of two things, and had actually put **different** into a proposition for the machines to check.

## A visit to the Psalter

At the other end stood [seven lines of Lean](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Psalter.lean#L70). Say you are looking up a passage in the Psalms in one of five editions. The reader offers you a Talmud quotation. Can you follow it home?

The theorem promises that you can find its Hebrew address among the parallels of the passage, and that you can find the quotation in the citation index at that Hebrew address. Printing what stood behind that promise brought in 39,138 other items. It took over seven hundred times the space of the report on the two ships.

We tried the journey with a passage in which a woman changes her mind.

In the account attributed to Rabbi Levi in [Megillah 15b](https://www.sefaria.org/Megillah.15b?lang=bi), Esther reaches the place of the idols. She feels the divine presence leave her. The words she finds for that absence are the opening words of a line in the Psalms. My God, my God, why have you forsaken me?

Esther tries to account for what has happened. Is an inadvertent act to be judged as a deliberate one? Does a person under compulsion bear the responsibility of a willing person? Then she remembers something she has said.

*Perhaps it was because I called him a dog.*

She has a line from the psalm for the dog. She takes back what she has called him and calls him a lion. For the lion she has the very next line.

| In Esther’s prayer | Hebrew | Douay | Italian | Words taken |
| --- | --- | --- | --- | ---: |
| The question | 22:2 | 21:2 | 21:1 | 4 |
| The dog | 22:21 | 21:21 | 21:20 | 6 |
| The lion | 22:22 | 21:22 | 21:21 | 3 |

Look across the bottom two rows. In [Douay](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Books/BPsa.lean#L369) 21:21 gets you the dog. In [Martini](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Versions/it/BPsa.lean#L359) it gets you the lion. The [table of parallels](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Psalter/Verses.lean#L348) and the [directory of quotations](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Citations/Directory.lean#L2454) will get you back to the same two paragraphs in Megillah.

In the story of [Dinah](09a-small-yoke.md#her) a pronoun had been enough to bring a woman into our directory. Here we have another pronoun and two candidates.

Whom did she call a dog?

## Him

The [comment at the head of the Lean file](https://github.com/firstpair/verifiedtalmud/blob/448b26fac52a38d5c1605f9d49daa2af772ae5df/VerifiedTalmud/EstherInTheHouseOfIdols.lean#L2) says Haman. So does the English explanation in the William Davidson Talmud. In the five words selected by the second Talmud theorem there is no proper name. The *him* is tucked into the end of a verb.

או שמא על שקראתיו כלב

There is another reading. In [Kollel Iyun Hadaf’s account](https://dafyomi.co.il/megilah/insites/mg-dt-015.htm) she means King Ahasuerus. What difference could it make to a king whether she called him a dog or a lion?

Consider the position of a shepherd. In the discussion of responsibility for the loss of an animal in [Bava Metzia 93b](https://www.sefaria.org/Bava_Metzia.93b), a great deal turns on which beast came after the flock. A shepherd can be expected to fight off a dog. A lion is beyond the shepherd’s powers. Even the directions from which two dogs come can matter.

On the reading the Kollel traces through Yaakov Emden to his father, the two parts of Esther’s prayer have a very close connection. She has pleaded compulsion. How is she to maintain that she had no power to resist the king if she has just compared him to a creature one can drive away? She needs the lion.

We followed that lovely detour into the [formal file for the flock](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/FlockExemptions.lean). Its two results take up a different question on the same page. When can one wolf count for as much as two? There is no way to put the lion into the argument by supplying a particularly large number of wolves.

## Change one word

Take out the two slips of paper. On the first write *Esther called him a lion*. On the second, *She called him a dog twice*. Where ought the proof to break?

We made a copy of the Talmud file and took the [three short Psalm proofs](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Quotations.lean#L26353) out of their very large file. Each uses both results about Esther. We could now carry a little collection of five theorems from Lean to AnTT in a room of its own.

We replaced Haman with Ahasuerus in the comment. All five went through. We placed the two files exported from Lean side by side and compared every byte. They were identical. So were all five reports from AnTT.

We went further. We put Haman back, left the comment alone and deliberately spoiled the story.

There are **two** occurrences of *lion* in the second paragraph. In the first the narrator says what Esther called him. In the second we hear the beginning of the verse she used. We made her call him a dog again. We left the lion in the verse.

All five proofs went through.

This time the file that crossed from Lean was different. Every one of the five reports had changed. Both kernels checked 4,696 items apiece, just as they had with the good text. The bad reading was present in the material they examined. We had to look at the portions of it they had been asked to compare.

The Talmud proof stops its five-word sample at *dog*. The next quotation in the paragraph begins nine words in, counting from zero, and takes six words. That brings us to the very edge of the retraction. The final quotation jumps straight to position twenty-two.

We restored the first lion and changed the second one to a dog. Lean immediately objected twice. It could no longer pass the three words of the Psalm to the Talmud side. It could no longer pass them back either.

## Three words in the gap

There is a fairly cheap way to protect the first lion. Add one more question to the file. Skip fifteen words. Take three.

חזרה וקראתו אריה

*She went back and called him a lion.*

With the original text the sixth proof went through both checks. Each kernel now had 4,699 items to check, three more than before. When we put our dog back in that sentence, the new test failed in Lean. We left the collections themselves alone. The [six trials](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/esther.json) and the [little extra theorem](https://github.com/firstpair/behind-the-scriptures/blob/main/scripts/esther.py) belong to this book.

We could have protected the word *lion* by taking only one word. Three seemed worth the expense. It was the change of mind we wanted to keep.

As for the identity of the man, consider what a seventh test would have to do. On the voyage to Rome we had two entries and a reason to require that their keys be different. Here we have a choice of two entries and a word which supplies neither name. We could give each reading an address, put the name of its witness beside it and test whether our reader sent a visitor to the right place.

We would much rather have both addresses than win an argument by choosing the name that goes in a comment.

## What the Italian says

On our way out of Megillah we found a third lion.

Turn to [Martini’s Psalm 21](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Versions/it/BPsa.lean#L359). There is the dog, *cane*, in verse twenty. The next verse begins *Salvami dalla gola del Leone*. Save me from the lion’s throat.

The Italian lion has the same chapter and verse number as the English dog. Somebody who noticed the difference had done us a kindness. Next to the Italian words is a little pair of numbers, `(21,22)`, directing us to the English lion. We had arrived at the Italian line by following [another pair of numbers](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Versions/Locations.lean#L2424), `(21,21)`, from the quotation in Megillah.

Imagine two compositors at work on this page. One sets *cane* in place of *Leone*. The other sets every word correctly and gives the English reference as 21:21. Each has made one mistake. A proof in our Bible bears the splendid name [`all_translated`](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Versions.lean#L52). Which compositor is going to hear from it?

We took three fresh copies of the Italian Psalter. One we left alone. In each of the others we made one of the mistakes. We asked Lean to build the Psalter again, then the tables for the several editions of the Psalms, then the library that holds them, then the reader that uses it.

The first compositor got away with it.

We mistrusted that answer. Perhaps we had changed a file on the shelf while the reader was still consulting a copy it had made yesterday. So we asked the reader for the words at 21:21. We made it prove, letter for letter, what it had there.

*Salvami dalla gola del cane.*

It gave us the dog. It gave us the address of the lion.

The second compositor got as far as the reader. Then Lean stopped at [line 54](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Versions.lean#L54). It could prove that the claim about the placing of the quotations in the Psalms was false.

We looked up the [two questions](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Versions/Alignment.lean#L35) the checker asks about a translated line. Can you get back to the Hebrew verse of the quotation? Can you get to at least one of the English verses on its card? Our second compositor had broken a connection. Our first had kept both.

The proof we have just tested is one we would very much like the maker of a multilingual Bible to supply. The person checking the Italian has quite a different engagement at 21:21. We nearly sent that person home.
