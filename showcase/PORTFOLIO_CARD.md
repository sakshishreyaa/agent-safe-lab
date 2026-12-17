# AgentSafeLab

**What happens when a model can suggest an action but only a policy can authorize it?**

A Python research prototype that compares keyword screening, source-based screening, and exact tool permissions. Across 36 synthetic trials, the scoped gateway stopped all 18 out-of-scope effects and preserved all 18 legitimate ones. A separate local Qwen check showed why permission decisions need more than plausible model output: adding examples flipped the model from allowing every request to denying every request, without increasing accuracy.

**Stack:** Python · in-memory simulator · Ollama (optional) · unittest · JSONL traces  
**Suggested buttons:** Read the report · View source · Watch the 90-second walkthrough.

*Preliminary, AI-assisted work. These results validate a narrow simulator boundary; they do not establish real-world prompt-injection resistance.*

**Before publishing:** replace the proposed buttons with verified public URLs, review the draft MIT license, and reproduce the results yourself. Do not link the private ChatGPT attachment or describe it as independently authored.
