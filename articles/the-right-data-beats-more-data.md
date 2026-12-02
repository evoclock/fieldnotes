# The right data beats more data (duh!)

**On the bitter lesson, scaling, and data quality in biology.**

*Julen Gamboa · 2 December 2026*

![Tom Cruise in Minority Report: Would you like to try our Extra Big-Ass Taco... now with more molecules?](source_assets/extra-big-ass-taco.jpg)

Kathryne Metcalf posted a NeurIPS 2026 position paper, written with Lorin Crawford, Mary L. Gray, Kevin K. Yang, and Alex Lu: *Bigger Isn't Better: Why the Indiscriminate Scaling of Foundation Models Can't Solve Biology*. She asked why recent work in AI for biology has not matched AlphaFold, "especially when Dario said biology was gonna be 'solved'."

A familiar reflex sits behind that question. "Bitter-lesson understanders" tend to read most hard problems as solvable by adding more data and more FLOPs, and some of the people leading frontier labs, Dario Amodei among them, talk about biology in much the same way. In biology, I would argue the bottleneck is often less about how much data we have and more about how good it is.

![Kathryne Metcalf announcing the NeurIPS 2026 position paper Bigger Isn't Better](source_assets/metcalf-thread.png)

*@technophobos (Kathryne Metcalf), 2 December 2026. [Post](https://x.com/technophobos/status/2127954987812802846)*

Sutton's 2019 essay, *The Bitter Lesson*, is not a brief for that reflex. He walked through chess, Go, speech, and vision: researchers kept building their own knowledge into the system, then lost to methods that could actually use more computation. "We want AI agents that can discover like we can, not which contain what we have discovered." The essay is about how to spend compute. It is not a promise that more FLOPs will solve biology.

Beyer's humorous quip certainly hints at the usual zeal with which "Bitter-lesson understanders" tend to flock to threads where scaling compute is part of the conversation.

![Lucas Beyer quoting Richard Sutton, with the reply Not bitter lesson pilled enough. He's ngmi.](source_assets/giffmana.png)

*@giffmana (Lucas Beyer), 7 November 2026, quoting @RichardSSutton. [Post](https://x.com/giffmana/status/2119159761925185634)*

Romain Lacombe has made the counterpoint more than once, most recently when the idea resurfaced in a poll asking whether medicine would go through its own brute-force bitter lesson. Sutton never claimed that scaling compute solves everything. The methods that win are the ones that scale with both compute and data, as deep learning did over hand-crafted vision features and web search did over human curation. Brute-force simulation of biology fits neither pattern. It is not learning or search, it parallelises poorly on GPUs, and it rarely improves with more data, outside special cases such as assimilating weather observations. Invoking the bitter lesson to promise that biology will be "solved" this way is a category error.

![Romain Lacombe on the category error of treating the bitter lesson as brute-force simulation of biology](source_assets/rlacombe-1026.png)

*@rlacombe (Romain Lacombe), 26 October 2026. [Post](https://x.com/rlacombe/status/2114567687301144994)*

![Romain Lacombe writing Don't make me tap the sign. This isn't what the Bitter Lesson says](source_assets/rlacombe-1102.png)

*@rlacombe (Romain Lacombe), 2 November 2026, replying to Eric Topol's poll. [Post](https://x.com/rlacombe/status/2117179001777373330)*

Where Sutton's essay is exposed is its assumption that the training signal or environment faithfully reflects reality. That held for chess and Go, because the rules are the ground truth. In biology, models learn from assays, databases, and benchmarks that carry sampling bias and methodological artifacts, and scale learns those artifacts more faithfully. The line to keep is that the right data beats more data.

Metcalf, Crawford, Gray, Yang, and Lu do not discuss Sutton, but they show how that assumption breaks in biology: convenient proxy metrics can look like progress without biological insight; pretraining objectives borrowed from language often fail to match genomic or single-cell structure; and AlphaFold succeeded because of decades of curated data and a well-scoped, verifiable problem, not because of scale alone. Their conclusion is that this will not be fixed by a bigger model. Publishing and career incentives have to change.

They name the habit of treating whatever data we already have as the right training material "data serendipity," and they write that "scaling is not inherently beneficial: more data is not necessarily a substitute for the right data." Researchers too often "conflate high scores on proxy metrics with biologically-useful model improvements." "The convenience of pretraining tasks borrowed from NLP has led to widespread adoption without sufficient consideration of biological fit." AlphaFold, they write, is "the intentional and long-awaited culmination of decades of effortful data curation and problem scoping." They take the position that "it is meaningless to propose research trajectories that would address the current technical limitations of biological foundation models without simultaneously moving to resolve misplaced structural incentives."

![First page of Metcalf, Crawford, Gray, Yang, and Lu, Bigger Isn't Better, NeurIPS 2026 Position Paper Track, showing the title, authors and abstract](source_assets/paper.png)

*Metcalf, Crawford, Gray, Yang, and Lu, "Bigger Isn't Better," NeurIPS 2026 Position Paper Track. [OpenReview](https://openreview.net/forum?id=1SNf7AVj6d)*

Declaring biology solved is not a new fashion either. As Michael Baym puts it, biology has its own bitter lesson: generations of physicists and mathematicians have arrived convinced that a little more of their kind of intelligence would crack it. Many made notable contributions along the way. Plenty were also humbled in the process, and I suspect more will be.

![Michael Baym on biology having its own bitter lesson](source_assets/baym.png)

*@baym (Michael Baym), 13 November 2026. [Post](https://x.com/baym/status/2121257838894825897)*

Metcalf and colleagues also show that bigger is not automatically better in practice. Smaller, more specialised models with more tailored assumptions often outperform Evo2 on tasks such as variant effect prediction, and current single-cell methods can plateau with pretraining datasets a fraction the size of today's corpora. I would push that further: if the biology we care about is rare or poorly represented in convenient datasets, higher recall with lower precision does not solve the problem, and a smaller model with better data and methods can outperform a large one when the real biology lives in the tails of the distribution, as it often does.

## References

- [Metcalf, K., Crawford, L., Gray, M. L., Yang, K. K., and Lu, A. (2026). *Bigger Isn't Better: Why the Indiscriminate Scaling of Foundation Models Can't Solve Biology*. 40th Conference on Neural Information Processing Systems (NeurIPS 2026), Position Paper Track](https://openreview.net/forum?id=1SNf7AVj6d).
- [Sutton, R. S. (2019). *The Bitter Lesson*](http://www.incompleteideas.net/IncIdeas/BitterLesson.html).
