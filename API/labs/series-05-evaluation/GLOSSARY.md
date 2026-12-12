# Series 5 glossary

[Back to the series](README.md)

## Accuracy

Number correct divided by the number of completed cases. Also report planned cases and any omissions.

## Agreement

The number of matching decisions divided by all assigned examples.

## API

An application programming interface. Here it lets your Python client request model output from SIU.

## API failure

The gateway did not return usable answer text, for example after a timeout. Count the failed request separately. An answer that comes back in the wrong format is a model error.

## Baseline

A fixed version used for comparison.

## Block

One repetition using all three settings on the same two questions.

## Candidate

A passage offered to the next selection step. A passage left off the shortlist cannot be moved to first place by the reranker.

## CI

Continuous integration. A service runs the checks whenever code changes.

## Citation

A passage ID such as A1 written after a claim. Check the passage for support and relevance.

## Contract

The required fields and types. Here the only key is status, with an HTTP integer or null.

## Correct refusal

An explicit NONE when the collection has no answer.

## Denominator

The number of eligible observations in a fraction. Always give both counts.

## Development set

Questions you can inspect while making changes.

## Embedding

A list of numbers representing text. Nearby vectors are possible matches, even when the words differ.

## Exit code

The number a process returns to its caller. Zero means success here.

## False approval

Passing an answer a reviewer rejected.

## False rejection

Failing an answer a reviewer accepted.

## Fixture

A file with fixed examples used to reproduce an experiment.

## Freeze

A record of exact files and settings made before looking at test results.

## Gateway

The SIU service that accepts requests and routes them to the requested model.

## Hash

A fingerprint of the exact selector settings.

## Held-out case

A question reserved for final evaluation and never used for tuning.

## Held-out set

Questions kept aside until the design is fixed.

## JSON

A text format for data. The number 429 differs from the string “429”.

## Judge

A model asked to evaluate another answer against a rule.

## Latency

Elapsed time from sending a request until the reply. Seconds include network and queue time.

## Leakage

A test result becomes easier because related examples helped tune the design.

## Live trial

A new request sent to SIU. Wording, availability, token use and timing can vary.

## Mean reciprocal rank (MRR)

Average of 1 divided by the correct position, using zero for a miss.

## MLflow

The local experiment tracker used in Lab 08. It stores parameters, scores and linked traces in this exercise.

## Paired comparison

Test both options on the same inputs. Compare outcomes within each pair before averaging.

## Pairing

Comparing settings on identical completed blocks.

## Paraphrase

The same information need expressed in other words. Keep close relatives in one split.

## Passage ID

A short label for a source paragraph. A1 means section A, paragraph one.

## Projection

A new record containing only explicitly chosen fields.

## pytest

A Python test runner. It checks assertions, such as whether a missing target earns zero reciprocal rank.

## Recall at k

With one target per question, the share of answerable questions whose target appears in the first k positions.

## Reference label

The expected passage ID or NONE, chosen before running a model.

## Refusal

An explicit NONE when the collection cannot answer.

## Regression

A new failure in behavior that previously worked.

## Release gate

A set of checks that must all pass before a change advances.

## Relevance

The cited passage must answer this question.

## Replay

Run local scoring code against stored responses. The supplied examples are teaching fixtures, not new calls.

## Reranking

Sorting those same candidates again for relevance.

## Risk points

A penalty chosen before testing. Larger numbers represent more harmful mistakes.

## Routing

Choosing which service queue should handle a question.

## Run

A record of one experiment with settings and measurements.

## Selector

The code or prompt that chooses a passage or refuses if no passage is supported.

## Shortlist

The four passages retained after initial retrieval.

## Support

Here a quote must match the first sentence of the cited passage exactly.

## TF-IDF

Term frequency times inverse document frequency. A way to weight matching words so words common across many passages usually carry less weight.

## Tie

A paired case where both versions are right or both are wrong.

## Token

A text unit counted by the model. The report totals tokens across paired calls.

## Trace

An ordered account of operations. A span records one operation.

## Unknown

A question the supplied passages cannot answer, even if the answer is available elsewhere.

## Virtual environment

A folder containing one project’s Python packages. Use its interpreter to run the project.

## VPN

A virtual private network. Use the SIU VPN for gateway access from off campus.

## Wilson interval

A range showing sampling uncertainty for a proportion under a binomial model.

## WSL

Windows Subsystem for Linux. It provides a Linux environment on a Windows computer.
