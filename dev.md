# Dev items

The 75 items of the `dev` split, by tier: what the dataset holds. The `test` split isn't shown, since it is never inspected item by item (spec §9). Written by `naa dev-items`.

In each item, the text attributed to a named actor is highlighted, with one style per actor, and the distractors are in italics (spec §5.3). The legend after the text says who each style stands for. Hover over a span to see its speaker and levels (spec §3), or its distractor type.

| Tier | Name | Items | Segments |
| --- | --- | --- | --- |
| [T0](#t0) | Distractors only | 14 | 0 |
| [T1](#t1) | Explicit direct | 9 | 10 |
| [T2](#t2) | Explicit indirect | 13 | 17 |
| [T3](#t3) | Several named speakers | 7 | 12 |
| [T4](#t4) | Local coreference | 17 | 28 |
| [T5](#t5) | Beliefs and descriptors | 5 | 9 |
| [T6](#t6) | Ambiguous or distant reference | 5 | 13 |
| [T7](#t7) | Implicit and discontinuous | 5 | 7 |

## T0

**Distractors only.** False positives: no gold segment at all. Caps: no speaker, up to 600 words.

> Barbadian bloggers have been among the most politically active in the Caribbean for some time now, and the general election in Barbados on 15 January triggered a major flood of commentary and analysis. The House of Assembly (established in the 17th century, soon after the island was first colonised by Britain) contains thirty seats, filled via first-past-the-post elections. Two major parties — the Barbados Labour Party (BLP) and the Democratic Labour Party (DLP) — competed for a majority. <i title="distractor: author_voice">Both parties are basically centrist, with few ideological differences (so few that in 2006 the head of the DLP and sitting Leader of the Opposition crossed the floor and joined the then BLP government).</i> The major issue in the election campaign, therefore, was whether the the country needed continuity of governance — under the BLP and Prime Minister Owen Arthur, who had governed for 14 years — or “change” and a fresh start, under the DLP and its leader, David Thompson.

<i>italics</i>: distractor (author_voice) · 159 words

<sub>global-voices-cheese-181-37818-01 · prototype · CC BY 3.0. This story by Nicholas Laughlin originally appeared on Global Voices on January 21, 2008: https://globalvoices.org/2008/01/21/barbados-time-for-change/</sub>

---

> <i title="distractor: named_no_attribution">The following day, Prime Minister Thompson named the members of his new Cabinet.</i> Bloggers had a lot to say about that too.

<i>italics</i>: distractor (named_no_attribution) · 22 words

<sub>global-voices-cheese-181-37818-08 · prototype · CC BY 3.0. This story by Nicholas Laughlin originally appeared on Global Voices on January 21, 2008: https://globalvoices.org/2008/01/21/barbados-time-for-change/</sub>

---

> In this roundup of blogposts from Gaza we hear from a teenager who just lost her friend and is scared for her own life, about a medical worker who was killed as he went to save someone, <i title="distractor: unnamed_source">and from a man who asserts his lack of political affiliation: “I'm not Fatah, not Hamas. I like vodka.”</i>

<i>italics</i>: distractor (unnamed_source) · 56 words

<sub>global-voices-cheese-181-54978-01 · CC BY 3.0. This story by Ayesha Saldanha originally appeared on Global Voices on January 6, 2009: https://globalvoices.org/2009/01/06/palestine-in-gaza-our-future-is-almost-destroyed/</sub>

---

> The video, by YouTube user Adampal2008, is here:
>
> <i title="distractor: named_no_attribution">The video, by the International Solidarity Movement, features children rummaging through the rubble of what was once their house – along with testimonials from children and their parents on the horrors of experiencing the Israeli air strikes.</i>

<i>italics</i>: distractor (named_no_attribution) · 45 words

<sub>global-voices-cheese-181-54978-03 · CC BY 3.0. This story by Ayesha Saldanha originally appeared on Global Voices on January 6, 2009: https://globalvoices.org/2009/01/06/palestine-in-gaza-our-future-is-almost-destroyed/</sub>

---

> As the Israeli attacks on Gaza continue, in this roundup of Gaza's blogs we hear about food shortages, the frustration of being stuck at home, the humour of medical workers – <i title="distractor: unnamed_source">and a question from a young boy: “Mama – why don't the Israeli soldiers think before they shoot people?”</i>

<i>italics</i>: distractor (unnamed_source) · 50 words

<sub>global-voices-cheese-181-55153-01 · CC BY 3.0. This story by Ayesha Saldanha originally appeared on Global Voices on January 10, 2009: https://globalvoices.org/2009/01/10/palestine-how-many-deaths-in-gaza-is-enough/</sub>

---

> The vaccine is given by an injection and works by reducing the amount of certain amyloid proteins, <i title="distractor: unnamed_source">which scientists believe are the cause of the illness</i>. <i title="distractor: document_source">The study says that the amount of amyloid proteins in different areas of the brain was reduced, in some cases, up to 50%.</i> In the lowest amounts, the protein was reduced 15.5%. In direct areas of the brain, such as the hippocampus and cerebral cortex, the reduction of the protein was 40-50%. Amyloid proteins, when over produced, are believed to cause the symptoms of the illness by forming masses in the brain, which spread. The vaccine involves injecting the mice with the protein and then the DNA vaccine. The vaccine codes itself to the protein, stopping the spread of the masses by not allowing the protein to reproduce.

<i>italics</i>: distractor (document_source, unnamed_source) · 134 words

<sub>wikinews-quote-rich-100-11-02 · prototype · CC BY 2.5. “Vaccine developed to fight Alzheimer's disease considered "promising"”, by Wikinews contributors (2006-06-13), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Vaccine_developed_to_fight_Alzheimer's_disease_considered_%22promising%22. Converted to plain text.</sub>

---

> The 60th Edinburgh Festival Fringe, <i title="distractor: quoted_title_or_scare_quote">the "world's largest arts festival"</i> opened on Sunday, August 6. It features more than 1,800 shows put on by 17,000 performers in 260 venues.
>
> The Fringe now dominates the group of annual arts festivals that draw 750,000 visitors to Edinburgh every year, last year 1.3 million tickets were sold for Fringe shows. Anyone can register, pay a fee, find a venue and put on a show at the Fringe, famous for its quirky choice of venues - this year, they include a double-decker bus, a swimming pool, tree and a toilet; and "Hamlet" is being performed in a bouncy castle.
>
> An estimated 160,000 people watched the Fringe Festival Cavalcade, a jamboree of more than 3000 marchers, which marks the launch of the Fringe.

<i>italics</i>: distractor (quoted_title_or_scare_quote) · 128 words

<sub>wikinews-quote-rich-100-12-01 · prototype · CC BY 2.5. “Edinburgh Fringe festival begins”, by Wikinews contributors (2006-08-09), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Edinburgh_Fringe_festival_begins. Converted to plain text.</sub>

---

> <i title="distractor: named_no_attribution">Australian comic Wil Anderson lays into the Catholic Church, including a send up of the late Pope John Paul II.</i> Breaking the Pope is about the infamous Magdalene laundries, religious-run workhouses for women in Ireland that existed until the mid-90s. "Mary and The Stripper" contrasts the tales of Mary Magdalene and a 21st-century stripper hooked on heroin.
>
> <i title="distractor: named_no_attribution">Danish-Egyptian comedian Omar Marzouk performs a standup routine on the Prophet Mohammed cartoon controversy.</i>

<i>italics</i>: distractor (named_no_attribution) · 71 words

<sub>wikinews-quote-rich-100-12-05 · CC BY 2.5. “Edinburgh Fringe festival begins”, by Wikinews contributors (2006-08-09), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Edinburgh_Fringe_festival_begins. Converted to plain text.</sub>

---

> Actor Mel Smith, who plays Winston Churchill in Allegiance had to go without lighting the trademark cigar, as smoking in an enclosed public space is now a crime in Scotland. <i title="distractor: unnamed_source">Officials threatened to close down the theater, the Assembly Rooms, if he lit up.</i>

<i>italics</i>: distractor (unnamed_source) · 44 words

<sub>wikinews-quote-rich-100-12-16 · CC BY 2.5. “Edinburgh Fringe festival begins”, by Wikinews contributors (2006-08-09), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Edinburgh_Fringe_festival_begins. Converted to plain text.</sub>

---

> The new initiative is dubbed "RE&lt;C", for "Renewable Energy Cheaper than Coal." <i title="distractor: document_source">It will "focus initially on advanced solar thermal power, wind power technologies, enhanced geothermal systems and other potential breakthrough technologies," according to the company's press release.</i>

<i>italics</i>: distractor (document_source) · 38 words

<sub>wikinews-quote-rich-100-38-01 · CC BY 2.5. “Google to invest in alternative energy”, by Wikinews contributors (2007-11-28), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Google_to_invest_in_alternative_energy. Converted to plain text.</sub>

---

> In late May to early June of 2008, <i title="distractor: unnamed_source">news broke that a previously undiscovered indigenous tribe had been found near the border between Brazil and Peru.</i> Worldwide media was quick to publish the story and the accompanying photographs taken by José Carlos Meirelles. The photos showed people in full body paint aiming bows at the overhead aircraft from which the pictures were taken. Wikinews covered the story as well.

<i>italics</i>: distractor (unnamed_source) · 69 words

<sub>wikinews-quote-rich-100-48-01 · CC BY 2.5. “Brazilian tribe is neither a new discovery nor a hoax”, by Wikinews contributors (2008-06-25), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Brazilian_tribe_is_neither_a_new_discovery_nor_a_hoax. Converted to plain text.</sub>

---

> <i title="distractor: unnamed_source">After this revelation, media newswires branded the original story a hoax. These hoax claims spread nearly as quickly as the original story. Rapidly, news sites even claimed that the photos were fake.</i> The true story, however, is more complicated than that.

<i>italics</i>: distractor (unnamed_source) · 41 words

<sub>wikinews-quote-rich-100-48-03 · prototype · CC BY 2.5. “Brazilian tribe is neither a new discovery nor a hoax”, by Wikinews contributors (2008-06-25), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Brazilian_tribe_is_neither_a_new_discovery_nor_a_hoax. Converted to plain text.</sub>

---

> <i title="distractor: unnamed_source">On Wednesday, it was announced that the UK heavy metal music act Black Sabbath was scheduled to play a final show with the band's original lineup, which consisted of lead vocalist Ozzy Osbourne, guitarist Tony Iommi, bassist Geezer Butler, and drummer Bill Ward.</i> The performance, dubbed “The Back to the Beginning” show, was slated for July 5, 2025 at Villa Park in the band's hometown of Birmingham, England. Rage Against the Machine guitarist Tom Morello was slated to serve as the event's musical director.
>
> It will be the band's first performance with the original lineup in 20 years. Original drummer Bill Ward departed the group in 2012 due to disputes regarding contracts. The band's final studio album 13 was recorded without him, and he was absent from the band's 81-date farewell tour in 2017 as well. Rage Against the Machine drummer Brad Wilk and Osbourne's backing band drummer Tommy Clufetos substituted Ward's percussion duties on the album and on the tour, respectively. Although the band's final show in 2017 was played to a sold-out crowd, the band had expressed their desire to do a "proper" farewell show that would include Ward.

<i>italics</i>: distractor (unnamed_source) · 191 words

<sub>wikinews-quote-rich-100-98-01 · CC BY 4.0. “UK heavy metal band Black Sabbath announces final performance with original lineup”, by Wikinews contributors (2025-02-10), licensed under CC BY 4.0: https://en.wikinews.org/wiki/UK_heavy_metal_band_Black_Sabbath_announces_final_performance_with_original_lineup. Converted to plain text.</sub>

---

> <i title="distractor: unnamed_source">All proceeds from the show were said to be donated to the charities Cure Parkinson’s, Birmingham Children's Hospital, and Acorns Children's Hospice.</i>

<i>italics</i>: distractor (unnamed_source) · 22 words

<sub>wikinews-quote-rich-100-98-03 · CC BY 4.0. “UK heavy metal band Black Sabbath announces final performance with original lineup”, by Wikinews contributors (2025-02-10), licensed under CC BY 4.0: https://en.wikinews.org/wiki/UK_heavy_metal_band_Black_Sabbath_announces_final_performance_with_original_lineup. Converted to plain text.</sub>

## T1

**Explicit direct.** Baseline. Caps: D1, R1, 1 speaker, up to 60 words.

> Living in Barbados added: “<mark title="Living in Barbados (D1, R1)">The elections saw very few women candidates nominated by either party.</mark>”

<mark>highlighted</mark>: Living in Barbados (organization) · 15 words

<sub>global-voices-cheese-181-37818-09 · prototype · CC BY 3.0. This story by Nicholas Laughlin originally appeared on Global Voices on January 21, 2008: https://globalvoices.org/2008/01/21/barbados-time-for-change/</sub>

---

> In his latest report, Palestinian photojournalist Sameh Habeeb says: “<mark title="Sameh Habeeb (D1, R1)">Note: I might stop reporting either if I die or I flee my home. Shells rain down beside my house now. Pray for me…Pray for Me….</mark>”

<mark>highlighted</mark>: Sameh Habeeb (person) · 35 words

<sub>Adapted: Lead-in and block quote rewritten as an inline quote.</sub>

<sub>global-voices-cheese-181-54978-a1-01 · CC BY 3.0. This story by Ayesha Saldanha originally appeared on Global Voices on January 6, 2009: https://globalvoices.org/2009/01/06/palestine-in-gaza-our-future-is-almost-destroyed/ Adapted for this dataset.</sub>

---

> Abu el Sharif writes at Shajar El Ba6a6a: “<mark title="Abu el Sharif (D1, R1)">What can I say, seriously? Thank God for everything, two weeks sitting at home…At least the People of the Cave were sleeping…But we're awake and watching, even if the world's become dark around us.</mark>”

<mark>highlighted</mark>: Abu el Sharif (person) · 42 words

<sub>Adapted: The Arabic original dropped; lead-in and English translation rewritten as an inline quote.</sub>

<sub>global-voices-cheese-181-55153-a1-01 · CC BY 3.0. This story by Ayesha Saldanha originally appeared on Global Voices on January 10, 2009: https://globalvoices.org/2009/01/10/palestine-how-many-deaths-in-gaza-is-enough/ Adapted for this dataset.</sub>

---

> In a follow-up post, Sean wrote this, among other things: “<mark title="Sean (D1, R1)">\[…\] If anything Americans can add peregruzka and perezagruzka to their Russian lexicon of tovarishch, borscht, vodka, glasnost, perestroika, da, and nyet. \[…\]</mark>”

<mark>highlighted</mark>: Sean (person) · 33 words

<sub>Adapted: Lead-in and block quote rewritten as an inline quote.</sub>

<sub>global-voices-cheese-181-61513-a1-01 · CC BY 3.0. This story by Veronica Khokhlova originally appeared on Global Voices on March 13, 2009: https://globalvoices.org/2009/03/13/russia-us-peregruzka-perezagruzka/ Adapted for this dataset.</sub>

---

> "<mark title="Matsumoto (D1, R1)">DNA vaccines are given by intramuscular injection, which stimulates the production of anti-amyloid-beta antibodies. In the early stage, we highly expect that DNA vaccination will prevent disease progression and, hopefully, normalize brain function</mark>," said Matsumoto.

<mark>highlighted</mark>: Matsumoto (person) · 35 words

<sub>wikinews-quote-rich-100-11-03 · prototype · CC BY 2.5. “Vaccine developed to fight Alzheimer's disease considered "promising"”, by Wikinews contributors (2006-06-13), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Vaccine_developed_to_fight_Alzheimer's_disease_considered_%22promising%22. Converted to plain text.</sub>

---

> We Don't Know Shi'ite, uses vox pops in the streets of Britain to highlight ignorance about Islam. The play's director Joshua Blackstone said, "<mark title="Joshua Blackstone (D1, R1)">Britain could work so much better as a multi-ethnic society if people were more open-minded. We could put to rest the stereotypes if there is more understanding,</mark>"

<mark>highlighted</mark>: Joshua Blackstone (person) · 50 words

<sub>wikinews-quote-rich-100-12-06 · prototype · CC BY 2.5. “Edinburgh Fringe festival begins”, by Wikinews contributors (2006-08-09), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Edinburgh_Fringe_festival_begins. Converted to plain text.</sub>

---

> An American tourist John McCabe visiting Edinburgh was unconvinced, saying "<mark title="John McCabe (D1, R1)">It seems the Stars and Stripes is an acceptable target in this liberal environment</mark>," and "<mark title="John McCabe (D1, R1)">I doubt the desecration of the Koran on stage would be tolerated. Free speech is one thing, but where's the proportionality? I certainly would not go and see this play.</mark>"

<mark>highlighted</mark>: John McCabe (person) · 55 words

<sub>wikinews-quote-rich-100-12-15 · prototype · CC BY 2.5. “Edinburgh Fringe festival begins”, by Wikinews contributors (2006-08-09), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Edinburgh_Fringe_festival_begins. Converted to plain text.</sub>

---

> "<mark title="William Burdett-Coutts (D1, R1)">I think it's absurd. In the context of an international festival like this, it's crazy. It's integral to the part of Churchill and it doesn't affect other people - it's just absurd.</mark>", William Burdett-Coutts, who runs the Assembly Rooms, said.

<mark>highlighted</mark>: William Burdett-Coutts (person) · 40 words

<sub>wikinews-quote-rich-100-12-17 · CC BY 2.5. “Edinburgh Fringe festival begins”, by Wikinews contributors (2006-08-09), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Edinburgh_Fringe_festival_begins. Converted to plain text.</sub>

---

> "<mark title="Lynas (D1, R1)">The point of doing it is that it is something the Maldives can lead the world in. No rich country has the excuse that it is too expensive and we can't do anything</mark>," Lynas said to the news agency Reuters.

<mark>highlighted</mark>: Lynas (person) · 40 words

<sub>wikinews-quote-rich-100-59-06 · prototype · CC BY 2.5. “Maldives to become the world's first carbon-neutral country”, by Wikinews contributors (2009-03-16), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Maldives_to_become_the_world's_first_carbon-neutral_country. Converted to plain text.</sub>

## T2

**Explicit indirect.** Paraphrase and mixed speech; short name forms. Caps: D2, R2, 1 speaker, up to 80 words.

> Barbados Free Press agreed that <mark title="Barbados Free Press (D2, R1)">the proposed integrity legislation was a major factor</mark>:

<mark>highlighted</mark>: Barbados Free Press (organization) · 13 words

<sub>global-voices-cheese-181-37818-05 · prototype · breaks the tier below on D · CC BY 3.0. This story by Nicholas Laughlin originally appeared on Global Voices on January 21, 2008: https://globalvoices.org/2008/01/21/barbados-time-for-change/</sub>

---

> <i title="distractor: named_no_attribution">On March 6, in Geneva, U.S. Secretary of State Hillary Clinton gave Russian foreign minister Sergei Lavrov a small box containing a red “reset” button with the Russian word peregruzka printed on it, which was meant as a symbol of better relations between the United States and Russia.</i> But the Russian word for ‘reset’ is perezagruzka, while peregruzka means ‘overcharged’ – and Lavrov didn't hesitate to point out <mark title="Sergei Lavrov (D2, R2)">the language error</mark>.

<mark>highlighted</mark>: Sergei Lavrov (person) · <i>italics</i>: distractor (named_no_attribution) · 71 words

<sub>global-voices-cheese-181-61513-01 · prototype · breaks the tier below on D, R, words · CC BY 3.0. This story by Veronica Khokhlova originally appeared on Global Voices on March 13, 2009: https://globalvoices.org/2009/03/13/russia-us-peregruzka-perezagruzka/</sub>

---

> However, Matsumoto also said that <mark title="Matsumoto (D2, R1)">patients who are experiencing "advanced cases" of the illness will have "irreversible damage" even if they received the vaccine</mark>.
>
> "<mark title="Matsumoto (D1, R1)">In advanced cases, however, neuronal loss and brain atrophy are very severe and irreversible. So it may be difficult to obtain clinical improvement with DNA vaccination</mark>," said Matsumoto.

<mark>highlighted</mark>: Matsumoto (person) · 52 words

<sub>wikinews-quote-rich-100-11-04 · prototype · breaks the tier below on D · CC BY 2.5. “Vaccine developed to fight Alzheimer's disease considered "promising"”, by Wikinews contributors (2006-06-13), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Vaccine_developed_to_fight_Alzheimer's_disease_considered_%22promising%22. Converted to plain text.</sub>

---

> <i title="distractor: non_statement">Fringe director Gudgin urged audiences to be selective,</i> saying that <mark title="Gudgin (D2, R1)">it would take five years, 11 months and 16 days to see all the shows back-to-back</mark>. The Festival is scheduled to end in August 28.

<mark>highlighted</mark>: Gudgin (person) · <i>italics</i>: distractor (non_statement) · 35 words

<sub>wikinews-quote-rich-100-12-02 · breaks the tier below on D · CC BY 2.5. “Edinburgh Fringe festival begins”, by Wikinews contributors (2006-08-09), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Edinburgh_Fringe_festival_begins. Converted to plain text.</sub>

---

> The Assembly venue, with theatres on George Street and the 800 Assembly Hall on the Royal Mile, said <mark title="Assembly (D2, R1)">it had sold 97,000 tickets by last Friday</mark> - more than the entire number it sold in 1999.

<mark>highlighted</mark>: Assembly (organization) · 36 words

<sub>wikinews-quote-rich-100-12-04 · breaks the tier below on D · CC BY 2.5. “Edinburgh Fringe festival begins”, by Wikinews contributors (2006-08-09), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Edinburgh_Fringe_festival_begins. Converted to plain text.</sub>

---

> The Scotsman newspaper's theater critic Joyce McMillan called <mark title="Joyce McMillan (D2, R1)">the Fringe "the most amazing barometer of world politics,"</mark> The Fringe tackled terrorism last year, following the July 2005 London bombings.

<mark>highlighted</mark>: Joyce McMillan (person) · 29 words

<sub>wikinews-quote-rich-100-12-12 · breaks the tier below on D · CC BY 2.5. “Edinburgh Fringe festival begins”, by Wikinews contributors (2006-08-09), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Edinburgh_Fringe_festival_begins. Converted to plain text.</sub>

---

> <i title="distractor: named_no_attribution">In Breasts and Burgers, a surrealist spectacle adapted from a play by 20th-century avant-gardist Guillaume Apolliniare - the US flag is ripped apart onstage each night.</i> Cecile Shea, the US consul in Scotland, has said <mark title="Cecile Shea (D2, R1)">the play could cause hurt to ordinary Americans</mark>.

<mark>highlighted</mark>: Cecile Shea (person) · <i>italics</i>: distractor (named_no_attribution) · 43 words

<sub>wikinews-quote-rich-100-12-13 · breaks the tier below on D · CC BY 2.5. “Edinburgh Fringe festival begins”, by Wikinews contributors (2006-08-09), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Edinburgh_Fringe_festival_begins. Converted to plain text.</sub>

---

> The Fringe Society, which represents the festivals managers and performers said <mark title="Fringe Society (D2, R1)">it was "deeply concerned about the council's decision to make these sharp increases in theatre licence prices"</mark>, adding that "<mark title="Fringe Society (D2, R1)">particularly the smaller venues who will suffer,</mark>".

<mark>highlighted</mark>: Fringe Society (organization) · 37 words

<sub>wikinews-quote-rich-100-12-20 · breaks the tier below on D · CC BY 2.5. “Edinburgh Fringe festival begins”, by Wikinews contributors (2006-08-09), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Edinburgh_Fringe_festival_begins. Converted to plain text.</sub>

---

> Page said that <mark title="Page (D2, R1)">Google's goal is "to produce one gigawatt of renewable energy capacity that is cheaper than coal,"</mark> and that <mark title="Page (D2, R1)">the company is "optimistic this can be done in years, not decades."</mark>

<mark>highlighted</mark>: Page (person) · 33 words

<sub>wikinews-quote-rich-100-38-03 · prototype · breaks the tier below on D · CC BY 2.5. “Google to invest in alternative energy”, by Wikinews contributors (2007-11-28), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Google_to_invest_in_alternative_energy. Converted to plain text.</sub>

---

> Rohan added that "<mark title="Rohan (D2, R1)">The only positive byproduct of this project that would be anything other than environmental is that it might make Google managers and executives even prouder of the fact that they work there, and it may help retain key employees who think their goal is to do good in the world.</mark>"

<mark>highlighted</mark>: Rohan (person) · 53 words

<sub>wikinews-quote-rich-100-38-06 · breaks the tier below on D · CC BY 2.5. “Google to invest in alternative energy”, by Wikinews contributors (2007-11-28), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Google_to_invest_in_alternative_energy. Converted to plain text.</sub>

---

> In its Sunday edition, British newspaper The Observer had a story called "Secret of the 'lost' tribe that wasn't" which was about this "discovery" and revealed that <mark title="Observer (D2, R1)">the tribe had in fact been known to scientists, including Fundação Nacional do Índio (FUNAI), the Brazilian protection agency for Indian interests</mark>.

<mark>highlighted</mark>: Observer (organization) · 49 words

<sub>wikinews-quote-rich-100-48-02 · breaks the tier below on D · CC BY 2.5. “Brazilian tribe is neither a new discovery nor a hoax”, by Wikinews contributors (2008-06-25), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Brazilian_tribe_is_neither_a_new_discovery_nor_a_hoax. Converted to plain text.</sub>

---

> "<mark title="Nasheed (D1, R1)">Climate change threatens us all. Countries need to pull together to de-carbonize the world economy. We know cutting greenhouse gas emissions is possible and the Maldives is willing to play its part</mark>," Nasheed said, adding that <mark title="Nasheed (D2, R1)">he hopes his plan will serve as a blueprint for other countries</mark>.

<mark>highlighted</mark>: Nasheed (person) · 48 words

<sub>wikinews-quote-rich-100-59-02 · prototype · breaks the tier below on D · CC BY 2.5. “Maldives to become the world's first carbon-neutral country”, by Wikinews contributors (2009-03-16), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Maldives_to_become_the_world's_first_carbon-neutral_country. Converted to plain text.</sub>

---

> Environmentalist Mark Lynas said that <mark title="Mark Lynas (D2, R1)">the plan could pay for itself in a decade, due to savings on oil imports. "It's going to cost a lot of money but it will also save a lot of money from not having to import oil</mark>," Lynas said.

<mark>highlighted</mark>: Mark Lynas (person) · 45 words

<sub>wikinews-quote-rich-100-59-05 · breaks the tier below on D · CC BY 2.5. “Maldives to become the world's first carbon-neutral country”, by Wikinews contributors (2009-03-16), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Maldives_to_become_the_world's_first_carbon-neutral_country. Converted to plain text.</sub>

## T3

**Several named speakers.** Telling explicit speakers apart. Caps: D2, R2, up to 3 speakers, up to 150 words.

> The Commonwealth Scientific and Industrial Research Organisation (CSIRO) has discontinued research into a type of Genetically Modified (GM) field pea that had been shown to be 100% protected against attack by pea weevils, a type of insect. The genetically modified field pea's protein was found to have a slightly altered structure which caused an allergic-style reaction in the lungs of mice and <i title="distractor: unnamed_source">led scientists to believe it could have similar effects on human lungs.</i><br>"<mark title="TJ Higgins (D1, R1)">That was enough to alert me to say this research should come to an end</mark>," CSIRO Plant Industry Deputy Director TJ Higgins said.

<mark>highlighted</mark>: TJ Higgins (person) · <i>italics</i>: distractor (unnamed_source) · 97 words

<sub>wikinews-quote-rich-100-1-01 · breaks the tier below on words · CC BY 2.5. “Australian science organisation discontinues genetically modified pea research”, by Wikinews contributors (2005-11-19), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Australian_science_organisation_discontinues_genetically_modified_pea_research. Converted to plain text.</sub>

---

> <mark title="Yoh Matsumoto (D2, R1)">Tests are going to soon be done on monkeys and if that turns out successful then tests on humans could be done in perhaps three years</mark>, said lead researcher Yoh Matsumoto of the Tokyo Metropolitan Institute for Neuroscience in Japan.
>
> "<mark title="Clive Holmes (D1, R1)"><ins>This work represents a promising new line of vaccine development but more research would be needed to see if this could be replicated safely in humans</ins></mark>," said Doctor Clive Holmes of the Alzheimer's Research Trust.

<mark>highlighted</mark>: Yoh Matsumoto (person) · <mark><ins>highlighted and underlined</ins></mark>: Clive Holmes (person) · 75 words

<sub>wikinews-quote-rich-100-11-01 · prototype · breaks the tier below on speakers · CC BY 2.5. “Vaccine developed to fight Alzheimer's disease considered "promising"”, by Wikinews contributors (2006-06-13), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Vaccine_developed_to_fight_Alzheimer's_disease_considered_%22promising%22. Converted to plain text.</sub>

---

> In 2003 18 of the 298 people testing the vaccine had symptoms of brain swelling and the trials were stopped. At least 6% of those testing the vaccine had an over-reaction, which caused swelling of the brain and some even suffered brain damage.
>
> <i title="distractor: unnamed_source">Researchers say the new development is "safe" but that it will be "years" before any real and extensive clinical tests of the vaccine begin.</i>
>
> "<mark title="Sam Gandy (D1, R1)">Any of these vaccines could prove safe and effective. But we are years away from seeing them widely used in clinical practice -- but perhaps as few as three years away</mark>," said chairman of the Alzheimer's Association's Medical and Scientific Advisory Council, Dr. Sam Gandy.
>
> "<mark title="Susanne Sorensen (D1, R1)"><ins>The findings support the idea that a vaccine is our best hope for fighting this devastating disease for which there is currently no cure</ins></mark>," said Doctor Susanne Sorensen, of the Alzheimer's Society.

<mark>highlighted</mark>: Sam Gandy (person) · <mark><ins>highlighted and underlined</ins></mark>: Susanne Sorensen (person) · <i>italics</i>: distractor (unnamed_source) · 144 words

<sub>wikinews-quote-rich-100-11-05 · prototype · breaks the tier below on speakers, words · CC BY 2.5. “Vaccine developed to fight Alzheimer's disease considered "promising"”, by Wikinews contributors (2006-06-13), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Vaccine_developed_to_fight_Alzheimer's_disease_considered_%22promising%22. Converted to plain text.</sub>

---

> Jesus: The Guantanamo Years is a one-man show by Abie Philbin Bowman, is playing to sell-out houses. <i title="distractor: named_no_attribution">In the show, Bowman plays Jesus, a bearded Middle Eastern man arrested by U.S. immigration officials and sent to the Guantanamo detention center in Cuba after confessing he was ready to die as a martyr.</i>
>
> Bowman says <mark title="Abie Philbin Bowman (D2, R2)">comedy can be an effective weapon if used responsibly. "Being Irish and having grown up in the 1980s I have a sense of my own culture having been hijacked by terrorists and people assuming all Irish were terrorists</mark>," he said.

<mark>highlighted</mark>: Abie Philbin Bowman (person) · <i>italics</i>: distractor (named_no_attribution) · 94 words

<sub>wikinews-quote-rich-100-12-10 · prototype · breaks the tier below on words · CC BY 2.5. “Edinburgh Fringe festival begins”, by Wikinews contributors (2006-08-09), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Edinburgh_Fringe_festival_begins. Converted to plain text.</sub>

---

> Former president of FUNAI, Sydney Possuelo, agreed that <mark title="Sydney Possuelo (D2, R1)">the publication of the photos was necessary to quell the doubt about the very existence such uncontacted indigenous peoples</mark>.
>
> Survival International, a human rights organisation formed in 1969 that campaigns for the rights of indigenous tribal and uncontacted peoples, admits <mark title="Survival International (D2, R1)"><ins>complicity in the distribution of the original story</ins></mark>. Survival International was instrumental in getting the original story international attention.
>
> Nevertheless, Survival International said <mark title="Survival International (D2, R1)"><ins>it did not mislead media because it never described the tribe as "lost"</ins></mark>.

<mark>highlighted</mark>: Sydney Possuelo (person) · <mark><ins>highlighted and underlined</ins></mark>: Survival International (organization) · 84 words

<sub>wikinews-quote-rich-100-48-05 · prototype · breaks the tier below on speakers, words · CC BY 2.5. “Brazilian tribe is neither a new discovery nor a hoax”, by Wikinews contributors (2008-06-25), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Brazilian_tribe_is_neither_a_new_discovery_nor_a_hoax. Converted to plain text.</sub>

---

> Marr, who now hosts a flagship Sunday morning show, The Andrew Marr Show, on which he has recently interviewed British Prime Minister David Cameron and ousted BP executive Tony Hayward, added: "<mark title="Andrew Marr (D1, R2)">OK – the country is full of very angry people. Many of us are angry people at times. Some of us are angry and drunk</mark>". <i title="distractor: unnamed_source">His comments sparked outrage from bloggers, one of whom dismissed them as "stupid generalisations." Another said that they were "sure that Andrew Marr did not mean all bloggers, but it is unfortunate that he did not seem to make much of a distinction in his statement."</i> <i title="distractor: unnamed_source">Another blogger, writing on Twitter, said they supported Marr's arguments. "Just read Andrew Marr's comments on blogging," they said. "I blog and I agree with most of what he says. I don't read blogs for news, doubt I ever will."</i>

<mark>highlighted</mark>: Andrew Marr (person) · <i>italics</i>: distractor (unnamed_source) · 142 words

<sub>wikinews-quote-rich-100-76-02 · breaks the tier below on words · CC BY 2.5. “Andrew Marr angers bloggers, describing them as 'inadequate, pimpled and single'”, by Wikinews contributors (2010-10-11), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Andrew_Marr_angers_bloggers,_describing_them_as_'inadequate,_pimpled_and_single'. Converted to plain text.</sub>

---

> Roy Greenslade, a professor of journalism at City University London, and former editor of the Daily Mirror, said: "<mark title="Roy Greenslade (D1, R1)">Aside from the paradox of him indulging in a rant to complain about other ranters, it is the one-sidedness of his argument that is so striking. None of us who write blogs are unaware of vituperative contributions from people who like to remain anonymous ... It's the price we \[bloggers\] pay –a small price, in my view– for a communications system that allows for public participation.</mark>" Greenslade added that he thought <mark title="Roy Greenslade (D2, R2)">Marr "seems to be damning the whole blogosphere when, as we all know, there are thousand upon thousand of bloggers who are making valuable public interest contributions on the net day by day, even hour by hour. Marr, to use an archaic but apposite idiom, simply can't see the wood for the trees."</mark>

<mark>highlighted</mark>: Roy Greenslade (person) · 142 words

<sub>wikinews-quote-rich-100-76-04 · prototype · breaks the tier below on words · CC BY 2.5. “Andrew Marr angers bloggers, describing them as 'inadequate, pimpled and single'”, by Wikinews contributors (2010-10-11), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Andrew_Marr_angers_bloggers,_describing_them_as_'inadequate,_pimpled_and_single'. Converted to plain text.</sub>

## T4

**Local coreference.** Pronouns; cue-less continuation segments. Caps: D3, R3, up to 3 speakers, up to 250 words.

> “<mark title="Bajan Dream Project (D1, R1)">The electorate faces a tough decision</mark>,” said The Bajan Dream Project on election day:
>
> <mark title="Bajan Dream Project (D3, R1)">The incumbent party, which has been in power for a little under fifteen years, has been the only government that many young Barbadians would have ever known. Old habits die hard and truthfully, this government has not performed too badly during its three terms insofar as employment and certain human development indicators are concerned. In addition, the ruling party ran a tough and convincing campaign that challenged Barbadians’ natural predilection for change, no doubt bolstered by an intensive media presence over the past three weeks</mark>.

<mark>highlighted</mark>: Bajan Dream Project (organization) · 99 words

<sub>global-voices-cheese-181-37818-03 · breaks the tier below on D · CC BY 3.0. This story by Nicholas Laughlin originally appeared on Global Voices on January 21, 2008: https://globalvoices.org/2008/01/21/barbados-time-for-change/</sub>

---

> But, <i title="distractor: document_source">although the polls suggested a close race</i>, the results on election night were decisive: the DLP won 20 of the 30 seats. “<mark title="Living in Barbados (D1, R1)">There will be a new government leading Barbados, and the new Prime Minister will be David Thompson</mark>,” wrote Living in Barbados, who also reported that:
>
> <mark title="Living in Barbados (D3, R1)">While PM Owen Arthur and deputy PM Mia Mottley safely held their seats, the 12% swing to the Dems led to a slew of defeats, including for nine ministers…. Some are contending that the late public push by the Dems’ support of introducing integrity legislation was a cause of a late surge in support.</mark>

<mark>highlighted</mark>: Living in Barbados (organization) · <i>italics</i>: distractor (document_source) · 102 words

<sub>global-voices-cheese-181-37818-04 · prototype · breaks the tier below on D · CC BY 3.0. This story by Nicholas Laughlin originally appeared on Global Voices on January 21, 2008: https://globalvoices.org/2008/01/21/barbados-time-for-change/</sub>

---

> The Bajan Dream Project, on the other hand, suggested that <mark title="Bajan Dream Project (D2, R1)">economic factors may have had much to do with the BLP's defeat</mark>:
>
> <mark title="Bajan Dream Project (D3, R1)">For the past term Barbadians saw skyrocketing food costs next to severe overruns on capital works projects; closure of small, black enterprises next to competition from monopolistic conglomerates; exclusion from referenda on unpopular and unwanted policies such as the CSME next to a government that resisted criticism; dwindling hopes for housing next to large-scale land sale for multimillion-dollar condominium developments and the inefficiency of poverty relief next to elected officials who appeared to be far-removed from the plight.</mark>

<mark>highlighted</mark>: Bajan Dream Project (organization) · 100 words

<sub>global-voices-cheese-181-37818-06 · breaks the tier below on D · CC BY 3.0. This story by Nicholas Laughlin originally appeared on Global Voices on January 21, 2008: https://globalvoices.org/2008/01/21/barbados-time-for-change/</sub>

---

> On 16 January, as David Thompson was sworn in as prime minister, Caribbean Lionesse wondered what policy changes the new government might introduce, and speculated about the political future of Owen Arthur:
>
> <mark title="Caribbean Lionesse (D3, R1)">There have been signs and rumours of tension in the BLP camp in recent times…. Clearly, since the Arthurian leadership aura did not extend to the rest of the party to give them victory this time (as it did in 2003 and DEFINITELY in 1999) he is no longer useful to the party.</mark>

<mark>highlighted</mark>: Caribbean Lionesse (person) · 85 words

<sub>global-voices-cheese-181-37818-07 · breaks the tier below on D · CC BY 3.0. This story by Nicholas Laughlin originally appeared on Global Voices on January 21, 2008: https://globalvoices.org/2008/01/21/barbados-time-for-change/</sub>

---

> Prof. Said Abdelwahed, who teaches English at Al-Azhar University, writes at Moments of Gaza:
>
> <mark title="Said Abdelwahed (D3, R1)">In Gaza, last night was so horrible with more than 60 air raids, added to non-stop tanks and artillery shelling to different places everywhere! No place is safe at any moment in Gaza! Words stand short from describing the horrors we have been through those days.</mark>

<mark>highlighted</mark>: Said Abdelwahed (person) · 60 words

<sub>global-voices-cheese-181-55153-02 · breaks the tier below on D · CC BY 3.0. This story by Ayesha Saldanha originally appeared on Global Voices on January 10, 2009: https://globalvoices.org/2009/01/10/palestine-how-many-deaths-in-gaza-is-enough/</sub>

---

> Rihanna's compatriot Cheese-on-bread! sums up the feeling of the Caribbean blogosphere in one pointed sentence:
>
> <mark title="Cheese-on-bread! (D3, R1)">All I know is that if she marries or for that matter reconciles with Brown, she's going to squander a lot of goodwill being sent her way.</mark>

<mark>highlighted</mark>: Cheese-on-bread! (organization) · 42 words

<sub>global-voices-cheese-181-60936-04 · breaks the tier below on D · CC BY 3.0. This story by Janine Mendes-Franco originally appeared on Global Voices on March 10, 2009: https://globalvoices.org/2009/03/10/caribbean-message-for-rihanna/</sub>

---

> Below are two comments from a 50-comment discussion of this post.
>
> Lyndon of Scraps of Moscow:
>
> <mark title="Lyndon (D3, R1)">The thing is, perezagruzka or perezagruzit’ has been used in the Russian press (in “analytical” pieces) for at least a few years with the meaning of “reset” a relationship or (to use a dead-tree media metaphor) turn over a new page. I have never seen “sbros” or any other word used in this context. So there was one right word – perezagruzka – and they f\*ed it up. Very disappointing, and there’s really no excuse or explanation for it but rank incompetence. There are enough people around the world who (having never interacted with actual Americans) believe in the stereotype of “tupye amerikantsy” without giving them additional ammo like this.</mark>

<mark>highlighted</mark>: Lyndon (person) · 126 words

<sub>global-voices-cheese-181-61513-02 · breaks the tier below on D · CC BY 3.0. This story by Veronica Khokhlova originally appeared on Global Voices on March 13, 2009: https://globalvoices.org/2009/03/13/russia-us-peregruzka-perezagruzka/</sub>

---

> Director Richard Franklin defended <mark title="Richard Franklin (D2, R1)">it as a comment on freedom of speech. "The most serious thing to come out of the war on terror is the excuse to create legislation against this freedom (of speech)</mark>" he told the Herald newspaper, "<mark title="Richard Franklin (D1, R3)">It is a symbolic thing and is intended as such.</mark>"

<mark>highlighted</mark>: Richard Franklin (person) · 50 words

<sub>wikinews-quote-rich-100-12-14 · prototype · breaks the tier below on R · CC BY 2.5. “Edinburgh Fringe festival begins”, by Wikinews contributors (2006-08-09), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Edinburgh_Fringe_festival_begins. Converted to plain text.</sub>

---

> "<mark title="Larry Page (D1, R1)">We see technologies we think can mature into very capable industries that can generate electricity cheaper than coal, and we don’t see people talking about that as much as we would like</mark>," said Google Co-founder Larry Page. "<mark title="Larry Page (D3, R1)">Solar thermal technology, for example, provides a very plausible path to providing renewable energy cheaper than coal... We are aware of several promising technologies, and believe there are many more out there.</mark>"

<mark>highlighted</mark>: Larry Page (person) · 69 words

<sub>wikinews-quote-rich-100-38-02 · breaks the tier below on D · CC BY 2.5. “Google to invest in alternative energy”, by Wikinews contributors (2007-11-28), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Google_to_invest_in_alternative_energy. Converted to plain text.</sub>

---

> "<mark title="Jordan Rohan (D1, R1)">I’ve written off Google’s competition as a threat to Google’s long-term market share gains</mark>," said Jordan Rohan of RBC Capital Markets. "<mark title="Jordan Rohan (D3, R1)">But I haven’t written off Google’s own ability to stretch too far and try to do too much. Ultimately, that is the biggest risk in the Google story.</mark>"

<mark>highlighted</mark>: Jordan Rohan (person) · 49 words

<sub>wikinews-quote-rich-100-38-05 · prototype · breaks the tier below on D · CC BY 2.5. “Google to invest in alternative energy”, by Wikinews contributors (2007-11-28), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Google_to_invest_in_alternative_energy. Converted to plain text.</sub>

---

> Travis Bradford, an analyst for Prometheus Institute for Sustainable Development, said <mark title="Travis Bradford (D3, R1)">he was having "a bit of trouble trying to figure out the business logic" of Google's move. "They don't have any advantage in doing this other than a big, huge pile of cash.</mark>"

<mark>highlighted</mark>: Travis Bradford (person) · 44 words

<sub>wikinews-quote-rich-100-38-07 · breaks the tier below on D · CC BY 2.5. “Google to invest in alternative energy”, by Wikinews contributors (2007-11-28), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Google_to_invest_in_alternative_energy. Converted to plain text.</sub>

---

> On the other hand, Brett Conrad, manager of the Blue Earth Fund, said that <mark title="Brett Conrad (D3, R1)">Google's $211 billion market capitalization and $13 billion cash "gives them a fighting chance" at succeeding in the energy market. "I think they're looking at a $7 trillion market. I think it would be as tough for Google to do it as a big oil company.</mark>"

<mark>highlighted</mark>: Brett Conrad (person) · 60 words

<sub>wikinews-quote-rich-100-38-08 · breaks the tier below on D · CC BY 2.5. “Google to invest in alternative energy”, by Wikinews contributors (2007-11-28), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Google_to_invest_in_alternative_energy. Converted to plain text.</sub>

---

> The Observer'''s article featured an interview with José Carlos Meirelles, one of a handful so-called sertanistas'' that work for the FUNAI. These are field agents that map the areas of uncontacted indigenous peoples, so that their habitat can be protected. He admitted that <mark title="José Carlos Meirelles (D2, R3)">his desire to protect these tribes had caused him to overstep his mission</mark>.

<mark>highlighted</mark>: José Carlos Meirelles (person) · 56 words

<sub>wikinews-quote-rich-100-48-04 · breaks the tier below on R · CC BY 2.5. “Brazilian tribe is neither a new discovery nor a hoax”, by Wikinews contributors (2008-06-25), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Brazilian_tribe_is_neither_a_new_discovery_nor_a_hoax. Converted to plain text.</sub>

---

> "<mark title="Stephen Corry (D1, R1)">These Indians are in a reserve expressly set aside for the protection of uncontacted tribes: they were hardly 'unknown'</mark>," said Stephen Corry, director of Survival International in a statement. "<mark title="Stephen Corry (D3, R1)">What is, and remains, true, is that so far as is known these Indians have no peaceful contact with outsiders.</mark>"

<mark>highlighted</mark>: Stephen Corry (person) · 49 words

<sub>wikinews-quote-rich-100-48-06 · breaks the tier below on D · CC BY 2.5. “Brazilian tribe is neither a new discovery nor a hoax”, by Wikinews contributors (2008-06-25), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Brazilian_tribe_is_neither_a_new_discovery_nor_a_hoax. Converted to plain text.</sub>

---

> "<mark title="Chris Goodall (D1, R1)">The Maldives could just give up. Its people could declare themselves climate change refugees and ask for sanctuary elsewhere. But the new government is taking a stand and asked us to give them a plan for a near zero-carbon economy</mark>," said Chris Goodall, the British climate change expert who led the development of the carbon-neutral plan. "<mark title="Chris Goodall (D3, R1)">We don't want to pretend that this plan is going to be easy to implement. There will be hiccups, and electricity supply will occasionally be disrupted. But we think that building a near-zero-carbon Maldives is a realistic challenge. Get it right and we will show the apathetic developed world that action is possible, and at reasonable cost.</mark>"

<mark>highlighted</mark>: Chris Goodall (person) · 113 words

<sub>wikinews-quote-rich-100-59-07 · prototype · breaks the tier below on D · CC BY 2.5. “Maldives to become the world's first carbon-neutral country”, by Wikinews contributors (2009-03-16), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Maldives_to_become_the_world's_first_carbon-neutral_country. Converted to plain text.</sub>

---

> British journalist Andrew Marr has angered bloggers by suggesting <mark title="Andrew Marr (D2, R1)">they are "inadequate, pimpled and single."</mark> Marr, who was formerly the BBC's political editor, also said that <mark title="Andrew Marr (D2, R2)">citizen journalism is "spewings and rantings of very drunk people late at night"</mark>. He made the comments at the Cheltenham Literary Festival, saying: "<mark title="Andrew Marr (D1, R3)">A lot of bloggers seem to be socially inadequate, pimpled, single, slightly seedy, bald, cauliflower-nosed young men sitting in their mother's basements and ranting. They are very angry people.</mark>"

<mark>highlighted</mark>: Andrew Marr (person) · 78 words

<sub>wikinews-quote-rich-100-76-01 · prototype · breaks the tier below on R · CC BY 2.5. “Andrew Marr angers bloggers, describing them as 'inadequate, pimpled and single'”, by Wikinews contributors (2010-10-11), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Andrew_Marr_angers_bloggers,_describing_them_as_'inadequate,_pimpled_and_single'. Converted to plain text.</sub>

---

> "<mark title="Murthy (D1, R1)">We know our viewers want commentary and analysis alongside their news and our blogs help us give more of that</mark>," Murthy said. "<mark title="Murthy (D3, R1)">Obviously we can't give opinion in the way bloggers who aren't also public service broadcasters can, but we enjoy reading other people's opinions and the best blogs are much more than rants, often breaking stories, too. And anyway, I like reading the occasional rant. But as a blogger if you offer up something to the wider world you should expect people to say what they think of it.</mark>"

<mark>highlighted</mark>: Murthy (person) · 90 words

<sub>wikinews-quote-rich-100-76-03 · breaks the tier below on D · CC BY 2.5. “Andrew Marr angers bloggers, describing them as 'inadequate, pimpled and single'”, by Wikinews contributors (2010-10-11), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Andrew_Marr_angers_bloggers,_describing_them_as_'inadequate,_pimpled_and_single'. Converted to plain text.</sub>

## T5

**Beliefs and descriptors.** Private states, non-verbal cues; role descriptors. Caps: D4, R4, up to 4 speakers, up to 350 words.

> Trinidadian blogger This Beach Called Life is of the opinion that <mark title="This Beach Called Life (D4, R1)">Brown will likely hit Rihanna again</mark>:
>
> <mark title="This Beach Called Life (D3, R1)">This was obviously no simple beating. I am no expert but I think Mr Brown will hit again and he may hit harder and choke longer next time. The message Rihanna is sending to domestic violence victims is that it wasn’t so bad. The message she is sending to abusers like Chris Brown is give her your best shot.</mark>

<mark>highlighted</mark>: This Beach Called Life (organization) · 76 words

<sub>global-voices-cheese-181-60936-02 · prototype · breaks the tier below on D · CC BY 3.0. This story by Janine Mendes-Franco originally appeared on Global Voices on March 10, 2009: https://globalvoices.org/2009/03/10/caribbean-message-for-rihanna/</sub>

---

> The religious theme received further impetus from the Racial and Religious Hatred Act introduced in the UK, which sought to give all faiths equal protection, was condemned by comedians such as Rowan Atkinson who feared <mark title="Rowan Atkinson (D4, R1)">it would turn satire into a criminal offence</mark>.

<mark>highlighted</mark>: Rowan Atkinson (person) · 43 words

<sub>wikinews-quote-rich-100-12-09 · prototype · breaks the tier below on D · CC BY 2.5. “Edinburgh Fringe festival begins”, by Wikinews contributors (2006-08-09), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Edinburgh_Fringe_festival_begins. Converted to plain text.</sub>

---

> Petrol Jesus Nightmare, from the Traverse Theatre Company features two Israeli soldiers holed up under fire, an apocalyptic thriller about the violent consequences of faith <i title="distractor: unnamed_source">has been seen as "prescient" of the ongoing Middle-east violence.</i>
>
> The Black Jew Dialogues and According to Jesus were other shows on offer. The Situation Comedy is a play from Israel about a suicide bombing written and performed by Robbie Gringras. According to Gringras, <mark title="Robbie Gringras (D4, R2)">it was inspired by true events, including suicide bombings in Israel</mark>.

<mark>highlighted</mark>: Robbie Gringras (person) · <i>italics</i>: distractor (unnamed_source) · 80 words

<sub>wikinews-quote-rich-100-12-11 · prototype · breaks the tier below on D · CC BY 2.5. “Edinburgh Fringe festival begins”, by Wikinews contributors (2006-08-09), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Edinburgh_Fringe_festival_begins. Converted to plain text.</sub>

---

> <i title="distractor: unnamed_source">Organisers of the Show have called for more funding, both from public sources as well as from private businesses, to help the show.</i>
>
> Anthony Alderson, the director of The Pleasance, told The Scotsman newspaper that <mark title="Anthony Alderson (D2, R1)">without further private sector funding the Fringe could start to shrink and lose its standing as the world's best festival</mark>. He feared that <mark title="Anthony Alderson (D4, R3)">the current rate of expansion is unsustainable without further support from businesses</mark>. The Fringe<br>director Paul Gudgin said last year that <mark title="Paul Gudgin (D2, R1)"><ins>the Festival would need to make a string of cutbacks if it was to combat major losses</ins></mark>.

<mark>highlighted</mark>: Anthony Alderson (person) · <mark><ins>highlighted and underlined</ins></mark>: Paul Gudgin (person) · <i>italics</i>: distractor (unnamed_source) · 96 words

<sub>wikinews-quote-rich-100-12-18 · prototype · breaks the tier below on D · CC BY 2.5. “Edinburgh Fringe festival begins”, by Wikinews contributors (2006-08-09), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Edinburgh_Fringe_festival_begins. Converted to plain text.</sub>

---

> Tony Iommi said, "<mark title="Tony Iommi (D1, R1)">It’s been an incredible journey, but it’s only fitting that it ends here, where it all began in Aston. \[...\] None of this would’ve been possible without Ozzy, Geezer, and Bill. What we created together was bigger than any one of us, and I’ll always be grateful for that.</mark>" According to Geezer Butler, "<mark title="Geezer Butler (D4, R1)"><ins>It'll be the first time the Black Sabbath played has played in Aston since we used to live there. And where we wrote most of our first album — places like Aston Community Center and Burlington Hall down High Street. \[...\] So it's a return home for us when it all started and it will be a very special occasion for us all.</ins></mark>"

<mark>highlighted</mark>: Tony Iommi (person) · <mark><ins>highlighted and underlined</ins></mark>: Geezer Butler (person) · 119 words

<sub>wikinews-quote-rich-100-98-02 · prototype · breaks the tier below on D · CC BY 4.0. “UK heavy metal band Black Sabbath announces final performance with original lineup”, by Wikinews contributors (2025-02-10), licensed under CC BY 4.0: https://en.wikinews.org/wiki/UK_heavy_metal_band_Black_Sabbath_announces_final_performance_with_original_lineup. Converted to plain text.</sub>

## T6

**Ambiguous or distant reference.** Competing compatible candidates; distant antecedents. Caps: D4, R5, any number of speakers, up to 600 words.

> Australia has a $100 million field pea industry, so substantial amounts of chemicals are used to protect the industry's crops against the pea weevil Bruchus pisorum, though some crops use organic control options. The pea weevil can cause yield losses of up to 30 per cent a year if left uncontrolled. So the CSIRO is in search of an alternative to using genetic modification. The CSIRO are not alone in the GM industry. Bayer and Monsanto are both privately owned corporations who also operate outside Australia's strict regulatory system. A spokeswoman for Bayer Crop Sciences said <mark title="Bayer Crop Sciences (D2, R1)">the CSIRO's decision had no impact on the firm's GM work</mark>. <i title="distractor: negated_speech">Monsanto has not responded to media inquiries.</i><br>Dr Higgins said <mark title="Higgins (D2, R1)"><ins>the findings proved the safety of Australia's strict research regulatory framework</ins></mark>.
>
> "<mark title="Higgins (D1, R5)"><ins>I think that this shows that the regulatory system works</ins></mark>," he said.
>
> "<mark title="Higgins (D3, R5)"><ins>The regulations are stringent, they are difficult, but on balance I'm very pleased as a consumer of food myself that these regulations are in place.</ins></mark>"

<mark>highlighted</mark>: Bayer Crop Sciences (organization) · <mark><ins>highlighted and underlined</ins></mark>: Higgins (person) · <i>italics</i>: distractor (negated_speech) · 165 words

<sub>wikinews-quote-rich-100-1-02 · prototype · breaks the tier below on R · CC BY 2.5. “Australian science organisation discontinues genetically modified pea research”, by Wikinews contributors (2005-11-19), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Australian_science_organisation_discontinues_genetically_modified_pea_research. Converted to plain text.</sub>

---

> Rev Donald Reid, a spokesman for the Festival of Spirituality and Peace, a religious gathering that runs alongside the Fringe, welcomed the focus on religion, calling <mark title="Donald Reid (D2, R1)">it a reflection of an upsurge in the thirst for faith and spirituality</mark>.
>
> "<mark title="Donald Reid (D1, R5)">Artists are testing the boundaries of how far they can go ... But religion should be able to be commented on and its absurdities pointed out.</mark>", he said.

<mark>highlighted</mark>: Donald Reid (person) · 67 words

<sub>wikinews-quote-rich-100-12-07 · prototype · breaks the tier below on R · CC BY 2.5. “Edinburgh Fringe festival begins”, by Wikinews contributors (2006-08-09), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Edinburgh_Fringe_festival_begins. Converted to plain text.</sub>

---

> Speaking of the religious motif, the festival director Paul Gudgin said, "<mark title="Paul Gudgin (D1, R1)">Clearly it's a very personal subject that artists and writers currently feel a particular need to explore,</mark>".
>
> "<mark title="Paul Gudgin (D1, R5)">It's either about what is happening with radical Islam or reflects interest and concern over the influence Evangelical Christians seem to be having in the United States</mark>," he told Reuters. Pointing to a "Da Vinci Syndrome", he said, "<mark title="Paul Gudgin (D1, R5)">All of a sudden, these topics are of huge interest. What has surprised me is the breadth of shows on offer.</mark>".

<mark>highlighted</mark>: Paul Gudgin (person) · 87 words

<sub>wikinews-quote-rich-100-12-08 · prototype · breaks the tier below on R · CC BY 2.5. “Edinburgh Fringe festival begins”, by Wikinews contributors (2006-08-09), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Edinburgh_Fringe_festival_begins. Converted to plain text.</sub>

---

> Mohamed Nasheed, the leader of the Maldives, has announced that <mark title="Mohamed Nasheed (D2, R1)">the country will become carbon-neutral within a decade by completely switching to renewable energy sources</mark>.
>
> "<mark title="Mohamed Nasheed (D1, R5)">We aim to become carbon-neutral in a decade</mark>," he said.

<mark>highlighted</mark>: Mohamed Nasheed (person) · 35 words

<sub>wikinews-quote-rich-100-59-01 · prototype · breaks the tier below on R · CC BY 2.5. “Maldives to become the world's first carbon-neutral country”, by Wikinews contributors (2009-03-16), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Maldives_to_become_the_world's_first_carbon-neutral_country. Converted to plain text.</sub>

---

> "<mark title="Nasheed (D1, R1)">We understand more than perhaps anyone what would happen to us if we didn't do anything about it or if the rest of the world doesn't find the imagination to confront this problem</mark>," Nasheed told Newshour in a telephone interview from the Maldives' capital of Malé.
>
> "<mark title="Nasheed (D3, R5)">So basically, we don't want to sit around and blame others, but we want to do whatever we can, and hopefully, if we can become carbon-neutral, and when we come up with the plan, we hope that these plans also will serve as a blueprint for other nations to follow. We think we can do it, we feel that everyone should be engaged in it, and we don't think that this is an issue that should be taken lightly.</mark>"

<mark>highlighted</mark>: Nasheed (person) · 125 words

<sub>wikinews-quote-rich-100-59-03 · prototype · breaks the tier below on R · CC BY 2.5. “Maldives to become the world's first carbon-neutral country”, by Wikinews contributors (2009-03-16), licensed under CC BY 2.5: https://en.wikinews.org/wiki/Maldives_to_become_the_world's_first_carbon-neutral_country. Converted to plain text.</sub>

## T7

**Implicit and discontinuous.** No-mention speakers; distant cues; segments crossing paragraphs. Caps: D5, R6, any number of speakers, up to 600 words.

> Dina Hazem posts at the group blog Moments of Gaza:
>
> <mark title="Dina Hazem (D5, R1)">I have just got back from the hospital. I can only wish that I did not go there…i cannot describe to you what kind of scene it was: the wounded were everywhere…some are even being treated on the floor..in the corridors…it is way over capacity…and every minute another wounded comes in…and another and another…and the worst part is that most of them are children. The cries of children do not stop throughout the hospital not for one minute. And the wounds are not just any wounds…hands chopped, faces covered with blood and victims bleeding from different places. Around me were 3 mothers crying out loud at the loss of their sons and daughters…finding no one to ask for help but God and only God himself…the looks of their helpless but angry eyes…weak but traumatized faces…make me wonder what kind of life they will be living for the next days or months or</mark>
>
> <mark title="Dina Hazem (D5, R1)">years…if they ever get to live. No one is being spared in Gaza.</mark>
>
> <mark title="Dina Hazem (D5, R1)">Everyone and I mean everyone is a target. It is not a daily trauma. It is a trauma by the hours..and the minutes. The scene alone made me feel hopeless and desperate enough to wish to die, rather than live in constant frustration and trauma.</mark>

<mark>highlighted</mark>: Dina Hazem (person) · 220 words

<sub>global-voices-cheese-181-54978-02 · prototype · breaks the tier below on D · CC BY 3.0. This story by Ayesha Saldanha originally appeared on Global Voices on January 6, 2009: https://globalvoices.org/2009/01/06/palestine-in-gaza-our-future-is-almost-destroyed/</sub>

---

> The Rihanna/Chris Brown headlines have been capturing the interest of bloggers Caribbean-wide recently, not only because Rihanna is Barbados-born and bred, but because the whole issue of domestic abuse hits really close to home.
>
> <i title="distractor: unnamed_source">Adding insult to injury for most bloggers are rumours that the pair have not only reunited, but allegedly got married,</i> prompting Cheese-on-bread!, a Barbadian blog that has long been an avid Rihanna supporter, to write a post highlighting <i title="distractor: quoted_title_or_scare_quote">“six reasons why Rihanna would marry Chris Brown”</i>:
>
> <mark title="Cheese-on-bread! (D5, R1)">1) She wanted to see Chris Brown in a suit. Granted, it's the most mature I've seen him look, since he often looks as though he's dressed by a group of deranged Sesame Street muppets. That suit would look real nice with a pair of handcuffs though…</mark>
>
> <mark title="Cheese-on-bread! (D5, R1)">5) She's getting bad advice. Already proven.</mark>
>
> The blogger goes on to say:
>
> <mark title="Cheese-on-bread! (D5, R5)">All last week the net was inundated with stories of her being back with Brown, married to Brown, pregnant for Brown, beating up Brown first and to be honest I'm over trying to figure out the truth from the lies.</mark>
>
> <mark title="Cheese-on-bread! (D5, R5)">I think the biggest problem with this drama is that both Rihanna and Chris Brown's publicists are spinning out of control. A lot of bs is being slung and I fear it's all for ‘operation save Chris Brown's career’ and not for Rihanna's benefit.</mark>

<mark>highlighted</mark>: Cheese-on-bread! (organization) · <i>italics</i>: distractor (quoted_title_or_scare_quote, unnamed_source) · 224 words

<sub>global-voices-cheese-181-60936-01 · prototype · breaks the tier below on D · CC BY 3.0. This story by Janine Mendes-Franco originally appeared on Global Voices on March 10, 2009: https://globalvoices.org/2009/03/10/caribbean-message-for-rihanna/</sub>

---

> <i title="distractor: author_voice">There is palpable disappointment in the regional blogosphere over the pop star's apparent unwillingness – or inability – to be a spokesperson for domestic violence.</i> Another Trinidad and Tobago-based blogger, Attillah Springer, writes a stirring letter to Rihanna:
>
> <mark title="Attillah Springer (D5, R1)">I don’t know if my words will have any effect on you, but I feel like I have to say it. The scary thing is that we are so comfortable with violence that your fans can get over Chris Brown’s behaviour. They say, small ting. Everybody has to get licks some time.</mark>
>
> <mark title="Attillah Springer (D5, R1)">This is a country where we make a lot of excuses for men’s violence against women. This is a country where little girls can be abducted, raped, killed and then you hear people call in to radio stations and condemn them for being too ‘fresh’.</mark>
>
> <mark title="Attillah Springer (D5, R1)">This scares me, Rihanna. Especially since women like you are role models. The epitome of this bizarre construct called modern woman. You, the post feminist self-determined Barbie, who have money, a top career, men the world over who practically worship you and thighs to make the rest of us women die of jealousy. You who are all these things can’t possibly accept such behaviour from a man.</mark>
>
> <mark title="Attillah Springer (D5, R1)">I fear that the news of your return to your abuser sets a bad precedent to all the Caribbean girls becoming women who admire you, your rise to fame, your spectacular claiming of Hollywood. You, a regular Bajan girl that could be any regular other girl from any regular other island.</mark>
>
> She adds:
>
> <mark title="Attillah Springer (D5, R5)">We have this way of thinking that doesn’t always take reason into consideration, because we think we’re in love. We would rather take the occasional licks than lonely nights or trying to find someone else to love us.</mark>
>
> <mark title="Attillah Springer (D5, R5)">And I look around at my other sister friends who are agonizing in relationships with men who either don’t deserve them…and I wonder about love and power and sex and if we will ever figure out how to balance them all.</mark>
>
> <mark title="Attillah Springer (D5, R5)">If women like you can negotiate around and past the problem of abuse and add your voices and your strength and your ideas to women who don’t have the resources or the confidence in their own voices to break themselves out of cycles of violence.</mark>

<mark>highlighted</mark>: Attillah Springer (person) · <i>italics</i>: distractor (author_voice) · 379 words

<sub>global-voices-cheese-181-60936-03 · prototype · breaks the tier below on D · CC BY 3.0. This story by Janine Mendes-Franco originally appeared on Global Voices on March 10, 2009: https://globalvoices.org/2009/03/10/caribbean-message-for-rihanna/</sub>

---

> Buster of Moscow Through Brown Eyes:
>
> <mark title="Buster (D5, R1)">Lyndon, I shared your reaction to the language gaffe at first. But there is, I think, a deeper problem.</mark>
>
> <mark title="Buster (D5, R1)">How do you seem like a serious diplomat trying to enter into an important renegotiation of binational relations when you start the process by bringing in a TOY?!</mark>
>
> <mark title="Buster (D5, R1)">I can only imagine what the Russians there thought of this gimmick. The translation issues just distracts one from how goofy and ridiculous this whole moment was. You say stereotype, they say generalization.</mark>

<mark>highlighted</mark>: Buster (person) · 86 words

<sub>global-voices-cheese-181-61513-03 · prototype · breaks the tier below on D · CC BY 3.0. This story by Veronica Khokhlova originally appeared on Global Voices on March 13, 2009: https://globalvoices.org/2009/03/13/russia-us-peregruzka-perezagruzka/</sub>

---

> Eternal Remont wrote this in a post titled “The Diplomacy of Cheese”:
>
> <mark title="Eternal Remont (D5, R1)">\[…\] Apparently this is what we can expect from our new Sec. of State, who must now renegotiate a milestone arms treaty with Lavrov, bring him around to eliminating Iran’s Israel-erasing nuclear weapons program, while simultaneously restoring confidence in allies who are nervously waiting for Washington to sell them down the river.</mark>
>
> <mark title="Eternal Remont (D5, R1)">How do you do this? With rubber chickens and hand buzzers, apparently. What about the whoopee cushions? That will really earn you respect at the negotiating table. \[…\]</mark>

<mark>highlighted</mark>: Eternal Remont (organization) · 92 words

<sub>global-voices-cheese-181-61513-04 · prototype · breaks the tier below on D · CC BY 3.0. This story by Veronica Khokhlova originally appeared on Global Voices on March 13, 2009: https://globalvoices.org/2009/03/13/russia-us-peregruzka-perezagruzka/</sub>
