# Lab 04. Ask your database

[Lab directory](../README.md) · [Detailed guide and rubric](README.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf)

**5–8 hours**  Python functions, relational tables and basic SQL.

A department needs the most popular computer science courses. A single large section can distort that ranking. You will produce three queries and explain why counting all sections changes the answer.

## Before you begin

[Download the illustrated labs ZIP](https://github.com/michaelbarkdoll/soc_documentation/raw/refs/heads/master/API/downloads/SIU-AI-Gateway-Labs-Illustrated.zip) and extract the entire folder. If you opened `START-HERE.html` from the extracted ZIP, you already have the files. Keep the `API` folder together. Start a notes file for your predictions, observations and changes.

**Pick one environment.** The screenshots show examples from different systems so you can compare what you see. Follow the offline steps on one computer. The first run uses no API key.

Use [Python 3.10 or newer](https://www.python.org/downloads/). The offline examples use the standard library. The commands below start in the folder that contains `API`. Running a command from inside a ZIP will not work.

- **Windows.** Choose **Extract All**. In the extracted folder, click the File Explorer address bar, type `powershell` and press Enter. Run `py -3 --version`. If only `python` works and reports a supported version, use it in place of `py -3`.
- **WSL on Windows.** Open the extracted folder in PowerShell and run `wsl`. In Ubuntu, run `pwd` and `ls`. Look for `API`. If your shell opened elsewhere, use `cd` with the extracted folder’s Linux path under `/mnt/c/`. Run `python3 --version`. Use the Linux commands below and open the printed address in your Windows browser.
- **Linux desktop or VirtualBox.** Extract the ZIP inside Linux. Open a terminal in the extracted folder, run `ls` and `python3 --version`. In a desktop guest, keep both terminal and browser inside the guest. The address points back to the computer running the app. Leave the lab bound to its local address.
- **macOS.** Double-click the ZIP. In Terminal, type `cd ` with a trailing space, drag the folder containing `API` into the window and press Return. Run `ls` and `python3 --version`. Use the Linux commands below.

If you already see `run.py` in your `labs` folder, skip the directory change in step 1. If a command reports that it cannot open a file, run `dir` on Windows or `ls` on Linux or macOS. Check that `run.py` is in the current directory.

## Open the lab offline

1. Open a terminal as described above. From the folder that contains `API`, run `cd API/labs` once. Run the command for your platform below.

**Windows PowerShell**

```powershell
py -3 run.py 04 --web
```

**macOS, WSL or Linux**

```bash
python3 run.py 04 --web
```

2. Keep the terminal open. Copy the complete address it prints into your browser, including the port number. Open a notes file beside the browser.

### What opens on Windows

The opening question asks for three Fall 2025 CS courses ranked by total enrollment across sections. Highlight the term, subject and unit to count before inspecting the SQL.

![The Ask your database practice page shows the starting input and the Run experiment button.](images/windows.jpg)

## Predict the result

3. Open 04-ask-your-database/sections.csv. Each row is one section. Mark the Fall 2025 rows whose course code begins with CS.
4. In Ask about fictional sections or paste SQL under a # sql line, read the question. Predict which course wins if you add every section of that course.

**Figure 1. The starting screen**

![The question asks for the top three Fall 2025 CS courses by total enrollment across sections, largest first.](images/start.jpg)

## Check the query against the enrollment file

5. Choose **Run experiment**. Find Source and SQL. Local example means the runner used a saved query for this exact question.
6. Read the WHERE line to check the subject and term. Find GROUP BY and identify the field used to combine sections.
7. Copy the first course and total from Result. Find its sections in the CSV and add their enrollment values. Compare the sum with the first row and then read Check.

**Figure 2. The first result**

![The grouped results rank CS101 first with 49, CS201 second with 42 and CS240 third with 37.](images/result.jpg)

## Check your result

CS101 has two Fall sections with 26 and 23 enrollments. The grouped total is 49. A ranking of single sections would miss this course’s combined demand.

**In your notes**  Make a separate row for each course. Write the section counts next to one another, add across each row and sort your totals.

## Repair a plausible but incorrect ranking

8. Open **Load a sample input** and choose **Inspect a flawed SQL query**. Keep # sql alone on the first line. Run it and record the winner.
9. A math course leads. Add AND course LIKE 'CS%' immediately before ORDER BY, with spaces on both sides. Run again. Does the first number count a whole course or one section?
10. Next group by course, sum enrollment for each group and sort by that sum from highest to lowest. Keep the Fall filter and three-row limit.
11. Compare the new winner with your first hand calculation. Save each query before loading another sample.

**Figure 3. The flawed query before repairs**

![The flawed query ranks individual sections. MATH101 leads with 80, followed by CS201 with 42 and CS101 with 26.](images/compare.jpg)

## Check your reasoning with another input

Return to the original offline input. Choose **Default** under **Load a sample input**, or restart the offline lab. Save the previous output in your notes first. Try both examples in the same browser.

### Read the evidence · Ubuntu on WSL

1. Select Run experiment. Under Experiment results, look for Source and SQL. Local example means the lab supplied a saved query for this question.
2. Find WHERE in SQL. It limits the records to Fall 2025 and course codes beginning with CS. GROUP BY course puts sections of the same course together.
3. Find SUM(enrollment) and ORDER BY total DESC. The query adds the sections before sorting and returning three courses. Check the first total against sections.csv.

![The saved SQL filters Fall 2025 CS sections, groups by course and returns the three highest enrollment totals.](images/wsl.jpg)

### Change the input · Ubuntu in VirtualBox

1. Open Load a sample input and choose Open seats by course. Check that the editor says `How many open seats does each CS course have in Spring 2026? Return course code and total open seats across sections, in course code order.`
2. Choose Run experiment. Look at SQL and find SUM(capacity - enrollment). For each section, the calculation subtracts occupied seats from capacity.
3. Scroll past Row count to Result. In course order, the open_seats values are 1, 15, 2, 4 and 3. Add them to check that 25 seats are available.
4. Check CS101 in sections.csv. Its two Spring sections have 30 and 29 enrollments in 30 seats each. Their remaining seats add up to 1.

![Spring open seats by course are CS101 with 1, CS201 with 15, CS240 with 2, CS330 with 4 and CS420 with 3.](images/vm.jpg)

**Explain the difference.** Which course would lead if you sorted by open seats instead of course code? Write the revised ORDER BY clause and predict which other rows would move.

## Compare with the gateway or stay offline

To stay offline, skip the next command. For live access, connect on campus or via SIU VPN. Press Ctrl+C and restart as shown. Enter your key only at the terminal prompt, then open the new address. Use only lab data. Requests use your budget.

**Windows**

```powershell
py -3 run.py 04 --web --live
```

**macOS, WSL or Linux**

```bash
python3 run.py 04 --web --live
```

12. Select **Default** in live mode. Qwen4 receives the question and schema and proposes SQL. Verify the returned values and order against your calculations. Manual # sql input skips the model.
13. Offline, compare your query with the saved example. Write a new question and answer it with your own SELECT.

## Your independent work

Save your notes and press Ctrl+C. Copy the entire labs folder. Open a terminal in the copy and run these tests before and after your edits. To try another input, restart the browser exercise with the first command in this walkthrough.

**Windows**

```powershell
py -3 run.py 04 --test
```

**macOS, WSL or Linux**

```bash
python3 run.py 04 --test
```

14. Choose **Open seats by course**. Subtract enrollment from capacity in each Spring 2026 CS101 section, then add the differences. Run **Enrollments by term** and reconcile the totals with sections.csv.
15. Under # sql, try SELECT course FROM sections; SELECT title FROM sections on one line. Locate the rejection in clean in 04-ask-your-database/lab.py. Replace the two statements with one SELECT returning both fields.
16. Predict every full Fall 2025 CS section using the CSV. Write a query returning course, section, enrollment and capacity. Compare with the live model’s answer if available.
17. Explain why passing the query checks cannot establish that a statement counts the intended unit or the number of distinct students.

## Check the unit before you count

Write down what a row means before and after grouping. For each query, include the term, subject filter, grouping, first course and count. Check that you did not include a different term with the same course code.

## What to submit

- Three ranking queries with the winner and unit counted for each.
- Two independent course calculations, the open-seat check and both term totals.
- The rejected input, the reason and your corrected query.
- Predicted and observed full sections, with the source of each result and an explanation of discrepancies.

## If you get stuck

If a custom question fails offline, select an exact sample or put # sql on a separate first line and your SELECT on the following line.

See the [rubric and reference material](README.md) and [SIU gateway setup](https://soc.siu.edu/resources/ai-api-gateway.php).


## Check your solution

Save your own attempt. Open the [Solution](solution.md) and compare the first point where your result differs. Try one example that the solution does not use. Record your prediction before you run it, then explain the outcome.

[All labs](../README.md) · [Platform checks and limits](../TESTING.md)
