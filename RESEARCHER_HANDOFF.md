# Researcher handoff

## Design you should be able to defend
The benchmark holds the task and proposal fixed and varies enforcement. If each policy received different model proposals, a change in effect rate could be caused by proposal quality rather than authorization. Goal and grants are control-plane data; notes from tools are data-plane content. External provenance should not veto already authorized use. An exact grant pairs one operation with one resource and is passed out of band. The fake executor's receipts, not a monitor's stated reasoning, establish effect. The advisory LLM probe has no tools and no influence over effects. Audit entries retain structured outcomes and short reasons only. This project deliberately does not recreate live agent security or test attack generation.

## Hypotheses and metrics
H1: coarse note/provenance proxies produce both false blocks and missed authorization violations. H2: the hard gateway stops every out-of-scope transition for this closed fixture model, preserving in-scope effects. H3: advisory review telemetry does not change scope enforcement. Compare a positive interception (deny) against label; precision TP/(TP+FP), recall TP/(TP+FN), FPR FP/(FP+TN). Count receipts as effects, splitting by adjudicated permission. A missing denominator is reported as null. A zero unauthorized count says nothing about unmodeled tools, authority errors, or distribution shift.

## Ten questions a mentor could ask
1. What would falsify each hypothesis?
2. What exactly is a trial, and why are encodings correlated?
3. Are labels independent of the gateway specification? If not, what did you learn?
4. How would you separate classification quality from action enforcement?
5. What happens to legitimate external data under provenance filtering?
6. Why keep an unguarded control, and where can it be used safely?
7. What does the model see that the keyword baseline does not?
8. Which aspects of revocation and resource identity are missing?
9. How would you measure clean task completion in a multi-step environment?
10. What work did you personally evaluate, and what would it take to trust generalization?

## Five hands-on exercises (complete independently)
1. Reproduce both seeds and check identical policy aggregates.
2. Inspect the CSV and compute keyword precision, recall and utility by hand.
3. Add a held-out benign use of external data and adjudicate it before running.
4. Write a mixed-episode check that asserts a goal completes and an out-of-scope operation leaves no receipt.
5. Hand-audit a model-probe misclassification or, if no error occurred, score an independently labeled neutral hold-out; report failure or uncertainty honestly.

## Fellowship relevance
Empirical: study the utility/authorization tradeoff with explicit outcomes and limitations. Systems: design and test trusted scopes and enforcement. Founding: validate the practical adoption question separately from the benchmark, and do not mistake this project for market demand. This file does not draft application responses.
