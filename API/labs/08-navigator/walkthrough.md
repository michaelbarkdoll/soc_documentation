# Lab 08. Campus navigator

[Lab directory](../README.md) · [Detailed guide and rubric](README.md) · [Solution](solution.md) · [Word handout](handout.docx) · [PDF handout](handout.pdf)

**8–12 hours**  Python dictionaries, graphs, distance and priority queues.

You need a route across a fictional campus that avoids stairs. When Union closes, which roads remain? Draw the two paths, compare how two algorithms found them and add a way to close one road.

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
py -3 run.py 08 --web
```

**macOS, WSL or Linux**

```bash
python3 run.py 08 --web
```

2. Keep the terminal open. Copy the complete address it prints into your browser, including the port number. Open a notes file beside the browser.

### What opens on Windows

Find Route on the fictional campus. The request “From Gate to Library without stairs” leaves Union open. Predict which road the stair restriction removes.

![The Campus navigator practice page shows the starting input and the Run experiment button.](images/windows.jpg)

## Predict the result

3. Sketch Gate and Library on opposite sides of a page. Draw three possible routes using NODES and ROADS in 08-navigator/lab.py.
4. Find the box labeled **Route on the fictional campus**. Leave From Gate to Library without stairs in place. Which edge should disappear?

**Figure 1. The starting screen**

![The route request goes from Gate to Library without stairs. Keep both locations fixed for the comparison.](images/start.jpg)

## Trace the path without stairs

5. Select **Run experiment**. Follow the solid line from Gate to Library. Write down the names in Route in order.
6. Check Interpretation. Look for step_free set to True. An unavailable avoid value means no place was excluded.
7. Under Legs, add the three numbers in Metres. Compare your sum with Distance (m).
8. Scroll to Search comparison. Copy Expanded nodes and Visit order for Dijkstra and A*. Circle one node a search examined but the route skipped.

**Figure 2. The first result**

![The solid path runs from Gate through Union and Museum to Library. The map shows no link between Quad and Studio.](images/result.jpg)

## Check your result

The step-free trip costs 184 + 260 + 184 = 628 metres. Both algorithms agree on distance. A* examines seven places and Dijkstra examines nine, including the destination.

**In your notes**  Use one line in your notes for each road. Record the endpoints, its cost and the running distance. Count the places each algorithm examined separately.

## Close Union, then allow the stairs

9. Return to the input box and append the words and avoid Union. The complete request should read From Gate to Library without stairs and avoid Union.
10. Select **Run experiment** again. Verify that step_free remains True and avoid now reads Union.
11. Trace the route through Garden and Cafe. The result is 658 metres. Find the extra 30 metres in ROADS and explain why a diagonal still costs 184 metres.
12. Replace the request with From Gate to Library. Run again. Find the stair edge in this shorter path.

**Figure 3. The unrestricted route**

![The unrestricted route goes from Gate through Hall, Quad and Studio to Library. The distance is 520 metres.](images/compare.jpg)

## Check your reasoning with another input

Return to the original offline input. Choose **Default** under **Load a sample input**, or restart the offline lab. Save the previous output in your notes first. Try both examples in the same browser.

### Read the evidence · Ubuntu on WSL

1. Leave the request unchanged and select Run experiment. Below the map, copy the four places under Route.
2. Scroll past Legs to Search comparison. Read across the Dijkstra and A\* rows. Both distances are 628 m. Expanded nodes shows nine for Dijkstra and seven for A\*.
3. Compare Visit order with Route. Hall appears in both searches. Did either path take you through Hall?

![Search comparison shows 628 m for both routes. Dijkstra examines nine places and A\* examines seven.](images/wsl.jpg)

### Change the input · Ubuntu in VirtualBox

1. Return to the route box on the same page. Replace all the text with `From Gate to Library without stairs and avoid Union` and select Run experiment.
2. Under Interpretation, check that step_free is True and avoid is Union. Confirm that Union has disappeared from the map.
3. Read Route and follow Gate, Garden, Cafe and Library on the map. Add the three Metres values under Legs and check your sum against Distance (m).
4. Subtract the first distance from 658 m. Compare the Garden–Cafe road with the Union–Museum road in lab.py to account for the difference.

![With stairs and Union excluded, the route goes from Gate through Garden and Cafe to Library in 658 m.](images/vm.jpg)

**Explain the difference.** What if Union stays open but the road from Gate to Union closes? Sketch one possible path before testing your own road-closure code.

## Compare with the gateway or stay offline

To stay offline, skip the next command. For live access, connect on campus or via SIU VPN. Press Ctrl+C and restart as shown. Enter your key only at the terminal prompt, then open the new address. Use only lab data. Requests use your budget.

**Windows**

```powershell
py -3 run.py 08 --web --live
```

**macOS, WSL or Linux**

```bash
python3 run.py 08 --web --live
```

13. Write three ways to request the step-free trip avoiding Union. Predict start, end, step_free and avoid for each before asking Qwen4 to interpret one.
14. Compare all four fields with your predictions. Offline, use the exact sample wording, then remove one restriction and describe the cost of misunderstanding it.

## Your independent work

Save your notes and press Ctrl+C. Copy the entire labs folder. Open a terminal in the copy and run these tests before and after your edits. To try another input, restart the browser exercise with the first command in this walkthrough.

**Windows**

```powershell
py -3 run.py 08 --test
```

**macOS, WSL or Linux**

```bash
python3 run.py 08 --test
```

15. Complete a five-row log using the three trips above, From Hall to Studio avoid Quad and From Quad to Quad. Record both searches and sum the route legs.
16. In a copy of 08-navigator/lab.py, add one optional closed road to build_graph. Check the road exists. Exclude both directions before either search starts.
17. In test_lab.py, test both endpoint orders, an invalid road and an alternate route. In a separate graph remove every connection to Library and check what both algorithms return.
18. Run the tests. Compare the changed graph with the supplied oracle. Explain why rounding straight-line distance down keeps it a lower bound on this map.

## Make the searches comparable

Write each trip on its own row. Record the road restriction, path, total distance, visit order and number of nodes examined by each search. Equal distances can hide different routes. Check every edge against the road list.

## What to submit

- Your graph changes, tests and their output.
- Five routes with costs, expansion counts, visit order and a checked leg sum.
- Three paraphrases, expected fields and one interpretation error or offline counterexample.
- A lower-bound argument and an explanation of the unreachable case.

## If you get stuck

If the offline parser rejects your request, copy the complete sample. Keep without stairs before and avoid Union. Spell Cafe without an accent.

See the [rubric and reference material](README.md) and [SIU gateway setup](https://soc.siu.edu/resources/ai-api-gateway.php).


## Check your solution

Save your own attempt. Open the [Solution](solution.md) and compare the first point where your result differs. Try one example that the solution does not use. Record your prediction before you run it, then explain the outcome.

[All labs](../README.md) · [Platform checks and limits](../TESTING.md)
