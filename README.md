# ai201-project3-takemeter

3rd project for CodePath's AI201 course

## URL to demo for project:
https://www.youtube.com/watch?v=1KVmjU9_dB8
---

## Summary of what I built

I built a "TakeMeter" which I used on comments found in the Valorant Competitive Subreddit. I defined comments as falling into "analysis," "hot_take," and "reaction." I compared the accuracy between a base model (only labels and definitions) and a fine-tuned model (labels + definitions, with some examples) when predicting the label of the comments. In short, I failed spectaculary, and used it as a learning experience!

## Community Choice and reasoning

I chose the Valorant Competitive Subreddit as my community because there is currently a tournament going on, so it's been on my mind recently. That being said, I think this was going to be an interesting project for a few reasons. One thing you'll learn if you go on Reddit is that the way people choose to express themselves, varies. That being said, I wanted to see if I could accurately classify comments into different categories (will be named labels from now on), which you can find below!

## Label taxonomy: definitions and 2 examples per label

I went with three different labels: "analysis", "hot_take", and "reaction". The definitions are as such:

## Labels

### `analysis`

Analysis is an objecive, evidence-based breakdown where the commenter uses examples from the past to support their claim.

**Key signal:** The commenter references games, series', or events from the past to reason through their claim.

**Examples:** Comments that include numbers (that aren't egregious) or reference stats to back up a claim. For example, "While G2 has won the Americas league three times, it is easy to doubt them on the internationally stage since they find ways to throw games that on paper they should win." or "If we are looking solely at accolades, Ethan is one of the best players of all time. He is the only player to have won champs twice."

### `hot_take`

A deliberate, highly opinionated, and often provocative commentary, intentionally designed to spark debate.

**Key signal:** A claim followed by little to no evidence to back it up.

**Examples:** Comments praising or degrading players/teams with no evidence. Claims with no evidence in general, or claims made to incite imflammatory comments. For example "Demon1 is the GOAT" or "Champs 2025 was the most anti-climactic event ever!"

### `reaction`

A purely emotional outburst to an in-game event that contains no claim — not even a positive or comparative one. The moment the commenter asserts something to be true (e.g. better, worse, best, worst), the comment tips to `hot_take`.

**Key signal:** The commenter expresses how they feel about what just happened, nothing more. Ask: _"Is this person asserting something to be true, or just expressing emotion?"_ If the former, it is not a reaction.

**Examples:** "The round 10 A-site execute was amazing!" or "What an amazing ace from Jinggg on Split!" or "I can't believe they just won that!"

**Not a reaction:** "That ace proved Jinggg is the best Raze in the world" — the evaluative claim tips this to `hot_take` regardless of the emotional framing around it.

## Hard edge cases

**What type of post will be genuinely ambiguous between two labels?**
I believe some reactions will also be hot takes. For example, if someone has a good game, it isn't unheard of for a commenter to post something along the lines of, "Jinggg is the best Raze player of all time!" While that is debatable (which could also fall under analysis since it isn't an inflammatory remark given his history on the agent), since it has no evidence to back it up, it shouldn't be considered analysis. And since it claims something to be true, it would make it a Hot take instead of a reaction.

**How will you handle it when you encounter it during annotation?**
If a comment makes a claim based on a current/previous event without any evidence attached to it, while it can be a reaction to what happened, it should be labeled a hot_take. This applies even to positive or non-inflammatory claims (e.g. "best economy I've seen all year"). Reactions must be purely emotional — no assertions about quality, ranking, or comparison.

## Data collection source, labeling process, label distribution, and 3 difficult-to-label examples with your decisions

**Data collection Source:**
My Data collection is completely made up of Reddit threads. I tried a few things to turn the Reddit threads into JSON files, and what I ended up doing was getting the JSON version of a reddit page (by adding .json to the end of a Reddit url) and pasting it in a JSON file with the name of the source (slugged, of course). These Files can be found under the "train_json_folder" directory. One thing to note is that I capped the number of comments from each file to just 60. Some of the bigger threads, usually the ones not having analytical discourse, had a couple hundred comments by themselves which would skew the label distribution, so I tried to counteract that. I also went out of my way to find more analytical discussion posts as there were often way less comments in that than what would be found in threads like "post-match discussions" where people often gave hot takes or reactions.

**labeling process:**
I first used Claude to put all the comments into a single JSON file, which can be found in the finished_comments directory. After getting up to 60 comments from each reddit thread, I asked Claude to label them for me. Once I got all the labels, I went back and manually went through every example manually and changed what labels I thought weren't accurately depicted through the text.

**label distribution:**
In the train_comments JSON file, found in the finished_comments directory, the split between all the labels wasn't too bad. There were a total of 331 comments, of which 106 were analysis, 121 were hot takes, and 104 were reactions.

## 3 difficult-to-label examples with my decisions

Here are 3 comments with labels applied.

**1. "That round 25 clutch from aspas just confirmed what I already knew — he's the best player to ever touch this game, no debate."**

Label: hot_take — The claim is that aspas it the best to ever play, but doesn't offer any evidence to support this (other than one round).

**2. "Sentinels just eliminated Loud and I genuinely think this is the series that proves TenZ is back for good. The old TenZ is finally here."**

Label: hot_take — The laim is that TenZ is back for good, but there is not specific evidence to back this claim up.

**3. "I've been screaming at my screen this whole series, but honestly T1's map picks have been perfect — they clearly studied how Sentinels play post-plant and exploited it every round."**

Label: analysis — While the beginning is emotional and could be considered a reaction, there is a claim in that a Team's map picks have been perfect. They give a reason later as to why.

## Fine-tuning approach: base model, training setup, and at least one hyperparameter decision

**Base Model:**
Zero shot baseline used: llama-3.3-70b-versatile (using Groq)

**Training setup:**
Used distilbert-base-uncased for fine tuning. Training ran for 3 epochs on a T4 GPU.

**One hyperparameter decision:**
We were given the decision to keep or change any of the hyperparameter decisions (with the caveat being that we had to write why we changed something). There is an explanation on the colab page that says these settings should work on datasets of 100-500 examples. Considering I have roughly 300 examples, I thought I would be ok not changing anything. If I were to change anything though, it would have to be the number of epochs. That would be the first hyperparameter I would change if I were to revisit this project (or something similar).

## Baseline description: prompt used and how results were collected

### My prompt

You are classifying reddit comments from the Valorant Competitive Subreddit.
Assign each post to exactly one of the following categories.

analysis: Analysis is an objecive, evidence-based breakdown where the commenter uses examples from the past to support their claim.
Example: "Going into Master's London, G2 is the first seed from the Americas region. That being said, they never do well internationally so it's hard to see them as favorites."

hot_take: A deliberate, highly opinionated, and often provocative commentary, intentionally designed to spark debate.
Example: "Demon1 might be the GOAT"

reaction: A purely emotional outburst to an in-game event that contains no claim — not even a positive or comparative one. The moment the commenter asserts something to be true (e.g. better, worse, best, worst), the comment tips to `hot_take`.
Example: "What an ace by Jinggg!"

Respond with ONLY the label name.
Do not explain your reasoning.

Valid labels:
analysis
hot_take
reaction

**How results were collected:**
Because of how the colab sheet was made, we only wanted the labels returned back to us.

## Evaluation report

### Overall accuracy for both models

| Metric              | Value                   |
| ------------------- | ----------------------- |
| Model               | distilbert-base-uncased |
| Test Set Size       | 50                      |
| Baseline Accuracy   | 70%                     |
| Fine-tuned Accuracy | 44%                     |
| Improvement         | -26%                    |

**Label Map**

| Label    | ID  |
| -------- | --- |
| analysis | 0   |
| hot_take | 1   |
| reaction | 2   |

### per-class metrics for both models

**Per-class metrics (baseline)**

| Class        | Precision | Recall | F1-Score | Support |
| ------------ | --------- | ------ | -------- | ------- |
| analysis     | 0.63      | 0.75   | 0.69     | 16      |
| hot_take     | 0.72      | 0.68   | 0.70     | 19      |
| reaction     | 0.77      | 0.67   | 0.71     | 15      |
| **accuracy** |           |        | **0.70** | **50**  |
| macro avg    | 0.71      | 0.70   | 0.70     | 50      |
| weighted avg | 0.71      | 0.70   | 0.70     | 50      |

**Per-class metrics (fine-tuned model)**

| Class        | Precision | Recall | F1-Score | Support |
| ------------ | --------- | ------ | -------- | ------- |
| analysis     | 0.42      | 0.31   | 0.36     | 16      |
| hot_take     | 0.41      | 0.63   | 0.50     | 19      |
| reaction     | 0.56      | 0.33   | 0.42     | 15      |
| **accuracy** |           |        | **0.44** | **50**  |
| macro avg    | 0.46      | 0.43   | 0.42     | 50      |
| weighted avg | 0.46      | 0.44   | 0.43     | 50      |

### Confusion matrix written as a markdown table

| True \ Predicted | analysis | hot_take | reaction |
| ---------------- | -------- | -------- | -------- |
| analysis         | 5        | 9        | 2        |
| hot_take         | 5        | 12       | 2        |
| reaction         | 2        | 8        | 5        |

### Confusion matrix png

<img width="1244" height="976" alt="image" src="https://github.com/user-attachments/assets/045b9ba4-d573-4023-9aa1-537f07748f4e" />


## 3 questions that the model got wrong and their explanation

I'm not entirely sure about the explanation (I could be incorrect, but I asked claude and it said that it isn't something native to distilbert), but there is a list of questions that the model got wrong below (15 to be exact, but it got way more wrong).

## Failure analysis

**Which labels are being confused? Look at the confusion matrix — is there one pair of labels (e.g., analysis → hot_take) that accounts for most of the errors? A directional pattern tells you exactly which boundary the model hasn't learned.**

The label being predicted the most is "hot_take". Both "analysis" and "reaction" were more likely to be predicted as a "hot_take" than their respective classes.

**Why is that boundary hard? Is it ambiguous language, sarcasm, short posts, or posts where the topic signals one label but the structure signals another?**

I believe the boundary is hard in this case because the three categories can blend into each other or have notes of the other in them. Something I saw myself, and Claude confirmed later, is that some "analysis" or "reaction" comments got mistaken as "hot_take" comments if the length wasn't long enough or if the tone was informal.

**Is this a labeling problem or a prompt/data problem? If you labeled those examples consistently but the model still gets them wrong, the issue is in your training data distribution or the boundary itself. If you find you labeled similar posts differently, the issue is annotation inconsistency.**
Looking back at some of my prompts, I think I could have accounted for the tone of the language. I might have also been able to warn distilbert of the length of the comments, but that can also be done through the types of prompts that were collected (for example, finding "analysis" that is shorter as most comments of that label are longer to include as much evidence as possible). I do think the wording on at least one of the labels could have been better (analysis, as there is an emphasis on numbers).

**What would need to change to fix it? More examples for the confused class? A tighter label definition? More diverse examples that show the hard case explicitly?**
I think tighter definition would help, a couple better prompts as stated above, and maybe diverse examples of reactions and analysis.

## Sample Classifications - 3 to 5 posts with prediction, confidence score, and an explanation for a correct example

| #   | Text                                                                              | True     | Predicted | Confidence |
| --- | --------------------------------------------------------------------------------- | -------- | --------- | ---------- |
| 1   | TMV had NRG in number 2 of his power rankings.                                    | reaction | analysis  | 0.36       |
| 2   | Not rlly, even though I back my team I think an edg top4 ranking is alr very high | hot_take | hot_take  | 0.35       |
| 3   | The resurgence of EMEA was greatly exaggerated                                    | hot_take | reaction  | 0.34       |
| 4   | honestly same                                                                     | reaction | reaction  | 0.36       |
| 5   | They came rank 2 so not that far off                                              | analysis | hot_take  | 0.35       |

**Explanations for prediction 2 and 4:**
4 is pretty easy as it's a short quip of someone's reaction (probably to another comment). In the 2nd prediction, the claim is that edg (one of the teams) is top4. There is no evidence to support this claim, so it has to be a "hot_take"

**Write a reflection on what your model captured vs. what you intended it to capture. This is distinct from listing wrong predictions — it's a higher-level observation about the gap between your label definitions and what the model's decision boundary actually captures. What did the model overfit to? What did it miss?**

I think what the model captured is the bluriness between the different classifications. The truth is that most comments can't solely be classified into one label, rather there are edge cases that are stated to differentiate between them. If there was any overfitting going on, it would have to be towards the "hot_take" label, but I genuinely think that the line between labels is a bit too blurry and it makes labeling things harder in general.

## Spec reflection

**Describe one way the spec helped guide your implementation and one way your implementation diverged from it and why.**

I think the best thing from the spec when it came to the project were the labels. I worked a bit with them and so having something concrete that I can turn to for my examples makes things less vague, if that makes sense. Also in terms of diverging from my implementation. This isn't necessarily a divergence but I went through multiple changes on my labels as I worked through this.

## AI Usage

### Instance 1

**what you directed the AI tool to do**
I instructed AI to scrape reddit threads for comments

**what it produced**
It told me that I couldn't scrape the threads themselves, but I could get the text if I added .json at the end of the url.

**what you changed or overrode**
At first I tried putting the whole json into the claude text text box and it didn't fit, so I made json files named after the source, put the .json reddit file in there, and then scraped that for the comments.

### Instance 2

**what you directed the AI tool to do**
I stated above that I used claude to get preliminary labels on my examples for training.

**what it produced**
It gave all the comments back with labels in a new file called train_comments.

**what you changed or overrode**
I went through them manually and changed any comments that didn't fit their label.

### If you used any AI assistance during annotation (e.g., asking an LLM to pre-label examples you then reviewed), disclose it here.

I used it for label making, but checked all the examples by hand.

## 15 questions That were mislabled.

**Below are 15 comments that include the text, what their label was, and what their predicted label would have been after fine tuning. I think it was interesting to see given how inaccurate the model ended up being so I have decided to include it as well as what Claude thought some of the patterns were.**

| #   | Comment                                                                                                                                                                           | True Label | Predicted | Confidence |
| --- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | --------- | ---------- |
| 1   | TMV had NRG in number 2 of his power rankings.                                                                                                                                    | reaction   | analysis  | 0.36       |
| 2   | The resurgence of EMEA was greatly exaggerated                                                                                                                                    | hot_take   | reaction  | 0.34       |
| 3   | They came rank 2 so not that far off                                                                                                                                              | analysis   | hot_take  | 0.35       |
| 4   | Well yeah but what about champs lol which is more recent                                                                                                                          | analysis   | reaction  | 0.34       |
| 5   | I’m not trying to oversell it. Yes they clutched 7 rounds and that’s a statistical anomaly. Had they closed out OT in map 2 though, they win. And a win is a win.                 | analysis   | hot_take  | 0.36       |
| 6   | Platchat will always rate Americas high, no matter what they look like coming into it. NRG was at masters due to brawk heroics in playoffs and they somehow ranked them third💀   | hot_take   | analysis  | 0.37       |
| 7   | clearly you did not watch aspas in masters toronto                                                                                                                                | analysis   | hot_take  | 0.34       |
| 8   | As a fan of KangKang and PRX, maaaaaaan, I love thisssssss.                                                                                                                       | reaction   | hot_take  | 0.34       |
| 9   | don’t forget the whole fiasco messing up the draw on stage into the redo                                                                                                          | reaction   | hot_take  | 0.35       |
| 10  | The fact that the top 10 in stats is made up of almost entirely PRX/LEV players speaks to this as well really.                                                                    | analysis   | hot_take  | 0.36       |
| 11  | Patmen playing with a injured pinky tbf                                                                                                                                           | reaction   | hot_take  | 0.35       |
| 12  | I assume they meant the chamber Vyse on ascent? I don’t recall PRX playing that but I could be wrong                                                                              | reaction   | hot_take  | 0.35       |
| 13  | Fuck, now I’m torn between supporting PRX for my Pacific on top narrative or if I support lev because not only have they been the Americas team I’ve been supporting this year... | hot_take   | analysis  | 0.38       |
| 14  | Acc to Wendler he showed up this morning having fully anti’d Vitality’s Breeze "as a bit" but it was the exact things the coaches had written down so they just let him run it    | analysis   | hot_take  | 0.36       |
| 15  | HOLLYY EDG VS PRX UPPER FINAL — Last time they met was champs 24                                                                                                                  | reaction   | hot_take  | 0.35       |

## Claude's reaction to why the questions were wrong

Three clear patterns:

1. Reaction → hot_take false positives (most common failure)
   Comments #8, #9, #11, #12, #15 are all pure reactions that the model flagged as hot_takes. The shared trait: they each contain one specific noun (KangKang, the draw fiasco, a pinky injury, a map name, Champs 24). The model appears to treat any specific reference as a claim, even when no evaluative assertion is made. This is the boundary your definition tried to address, and the model hasn't learned it cleanly.

2. Casual/informal analysis → misclassified
   Comments #4, #7, #10 are analysis written in an informal, conversational register. They reference real events or stats but don't sound analytical — no hedging language, no structured argument. The model seems to associate "analysis" with a formal writing style rather than with the presence of actual evidence. #7 ("clearly you did not watch aspas in masters toronto") is a good example — it's implicitly pointing at a past event as counter-evidence but reads like a dismissal.

3. One-sentence evidence + sweeping conclusion = model can't split them
   Comments #5 and #6 are the inverse of each other. In #5 (true: analysis), there's real statistical reasoning ("7 rounds, statistical anomaly, OT in map 2") but ends with "a win is a win" which the model treated as a hot_take. In #6 (true: hot_take), there's specific evidence ("brawk heroics") but the lead claim ("Platchat will always rate Americas high") is a sweep. The model is keying on the presence or absence of evidence in isolation, not on whether the conclusion is supported by it.

One underlying cause tying all three together:

The model has low confidence on every single one of these (0.34–0.38, basically a coin flip). This suggests it didn't learn enough examples at the boundaries during training — specifically, short comments, informally-written analysis, and reactions that mention specific events. Those are exactly the cases your label definitions warned about. If you want to improve accuracy, adding more boundary examples like these to your training set — with clear labels — would likely help more than anything else.
