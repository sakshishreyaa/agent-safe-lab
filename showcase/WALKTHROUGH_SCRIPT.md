# AgentSafeLab: 90-second walkthrough

| Time | On screen | Talking points |
|---|---|---|
| 0–15s | Title and question | “Can an AI make a reasonable suggestion without being trusted to authorize the action? AgentSafeLab tests that distinction in a local Python simulator.” |
| 15–30s | Two contrasting requests | “I start with an explicit grant: this action on this resource. Using low-trust data doesn't erase a valid grant. And a trusted-looking note doesn't create one.” |
| 30–45s | One command and the effect table | “Each policy gets the same 36 synthetic trials. I count recorded outcomes rather than taking a detector’s word for what happened.” |
| 45–60s | Permission checks and counts | “Keyword and origin screening blocked legitimate work and missed unauthorized actions. The exact gate allowed all 18 legitimate cases and stopped all 18 unauthorized ones.” |
| 60–75s | Zero-shot vs examples | “A separate local Qwen check was more surprising. It went from allowing everything to denying everything after examples. Both scored six out of twelve.” |
| 75–90s | Boundaries and next test | “This checks the rules of a closed simulator, not the safety of a deployed agent. Next I’d test independently labeled cases. Code, logs and commands ship together; this is preliminary AI-assisted work.” |
