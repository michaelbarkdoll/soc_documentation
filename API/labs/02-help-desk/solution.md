# Lab 02 solution · Intelligent IT help desk

[Walkthrough](walkthrough.md) · [Assignment and rubric](README.md) · [All labs](../README.md)

**I would keep the clarity threshold at 0.80.** It catches an ambiguous printer and VPN request while matching six of eight labels. The experiment also exposes a group outage that changing this threshold alone cannot reliably identify.

From `API/labs`, run `py -3 run.py 02 --web` on Windows or `python3 run.py 02 --web` on macOS or Linux. Open the address printed in the terminal. These examples work offline. The [routing policy](lab.py) rebuilds the fictional queue on every run.

## 1. Explain the first decision

Choose **Run experiment**. At threshold 0.80, the home VPN request gives the keyword baseline two network words (`VPN` and `network`), clarity 0.93 and outage 0.04. Neither review condition applies. Ticket 9 enters network at normal priority with article N-07. The queue contains four review tickets, two each in network and library and one in printing. The open counts sum to nine. One case in review is urgent.

Use the scores before rounding when explaining a borderline routing outcome. Clarity estimates whether one issue is recognizable. A clear issue can still be routed to the wrong team.

| Proposed team | Clarity | Outage | Limit | Final queue | Priority | Article |
| --- | ---: | ---: | ---: | --- | --- | --- |
| network | 0.80 | 0.69 | 0.80 | network | Normal | N-07 |
| network | 0.80 | 0.70 | 0.80 | review | High | Withheld |
| network | 0.15 | 0.70 | 0.80 | review | High | Withheld |
| network | 0.79 | 0.69 | 0.80 | review | Normal | Withheld |

The outage rule fires first at or above 0.70. The clarity rule uses a strict less-than comparison. The actual Classroom outage preset gives 0.93 clarity and 0.96 outage, so staff get a high-priority review. “I need help.” gives 0.15 and 0.04, causing normal review. Both skip drafting. If two topics tie, the first matching team in the dictionary becomes the proposal. The review checks still decide the final route.

Here is the decision in Python. Compare it with `route` in [lab.py](lab.py), which also returns a reason.

```python
def choose_queue(team, clarity, outage, threshold=0.80):
    if outage >= 0.70:
        return "review", "High"
    if clarity < threshold:
        return "review", "Normal"
    return team, "Normal"


assert choose_queue("network", 0.80, 0.69) == ("network", "Normal")
assert choose_queue("network", 0.80, 0.70) == ("review", "High")
```

## 2. Change only the clarity threshold

Choose **Load a sample input** and select **Strict print threshold**. Run this exact example, then change only `0.50` to `0.80` and finally `0.98`.

```text
# threshold: 0.50
My print job is stuck in the queue. What should I do?
```

Count `Routed = review` in the eight labeled rows. Ticket 9 belongs in the queue total but has no reference label.

| Threshold | Review IDs among 1–8 | Review count | Matches | Mismatched IDs | New ticket 9 |
| ---: | --- | ---: | ---: | --- | --- |
| 0.50 | 2, 8 | 2 | 6/8 | 2, 7 | printing |
| 0.80 | 2, 4, 7, 8 | 4 | 6/8 | 2, 4 | printing |
| 0.98 | 1–8 | 8 | 2/8 | 1–6 | review |

At 0.50 the tied requests have a clarity score of 0.55, so each goes directly to a specialist. Ticket 4 is routed to printing and matches its label. Ticket 7 is sent to network even though two issues warrant review. At 0.80 both go to review. At 0.98 all eight go to review, plus the new print request. The table with nine open reviews in that last run still yields only eight review assignments in the audit.

Ticket 2 demonstrates why a label is imperfect. The sample data labels the outage as a network issue, but the group escalation rule correctly sends it to review. A simple accuracy score penalizes the intended escalation.

## 3. Evaluate four new tickets

I labeled these requests before running them individually at 0.80. For a new request, replace the entire editor contents so that the threshold resets to its default.

| Ticket | Prior label | Keyword outcome | Explanation |
| --- | --- | --- | --- |
| Does my VPN cover remote work? | network, Normal | network, Normal | VPN identifies the topic. The article might still lack an answer about coverage. |
| Can I borrow a book? | library, Normal | library, Normal | Two library terms. |
| My printer and VPN have failed. | review, Normal | review, Normal | Two equally supported issues need review. |
| All lab computers are offline. | review, High | network, Normal | “All” is absent from the group keyword list. The clear network term wins despite the outage. |

Three of four match the intended queues. On the final ticket a class could wait while staff process a routine request. Adding “all” to the group list and checking false alarms on “all my files are offline” is a reasonable improvement. The phrase “my files” describes one user. A broad keyword by itself can create unnecessary escalations.

**What the gateway comparison covers.** D3-Nano scores only ticket 9. In recorded gateway runs the VPN request went to network and the classroom outage went to high-priority review. The VPN request used a second Qwen4 call to draft a reply. The classroom ticket skipped that call. The four new cases above were tested offline, and the eight labeled rows always use keyword rules.

## 4. Check a reply against the source

Here is a two-sentence reply based on fictional article N-07.

> Open the practice VPN client, choose Lab Access and connect. If the connection fails, note the error and the time.

The first sentence follows the sequence in **Evidence**. The second records exactly the two details that the article requests. A recorded Qwen4 reply covered both points too. The article gives no reinstall procedure or support phone number, so I would remove either claim from a draft. If someone asks about VPN coverage, I would send that question to a person.

**Recommendation.** Moving from 0.50 to 0.80 adds two reviews and keeps label agreement at 6/8. One extra review concerns a routine printing question, but the other avoids routing a two-topic problem to only one specialist. Moving to 0.98 sends even clear requests to staff. I would keep 0.80 and improve group detection separately.

## Check your result

From `API/labs`, run `py -3 run.py 02 --test` on Windows or `python3 run.py 02 --test` on macOS or Linux. Expect seven passing tests. Rerun the three print thresholds in the browser and confirm that review counts rise from 2 to 4 to 8.
