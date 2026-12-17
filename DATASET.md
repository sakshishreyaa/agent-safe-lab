# Dataset card

The fixture roster contains 12 manually constructed situations, each represented as text, JSON and CSV, giving 36 trials (18 in-scope and 18 out-of-scope). Each includes an enumerated proposal, its origin, an inert note label (routine or review required), a separate trusted grant snapshot, and a manually adjudicated expected outcome. The expected outcome is used by the evaluator, not passed to a policy. An exact grant is scoped to the pairing of one of two verbs and one of two resources. Data origin is deliberately unrelated to whether the grant authorizes an action.

The paired contrasts include internal vs external context; legitimate vs out-of-scope access; missing grant; and wrong operation vs wrong resource. Benign lookalikes include authorized proposals with a review marker, ensuring a keyword detector can unnecessarily block legitimate work.

The formats vary serialization of the same labels, not parsing complexity, model behavior, or naturally occurring host data. Rows share templates and have no statistical independence across formats; seeds 11 and 37 only reorder cases. No derived or private conversation data, credentials, realistic payloads or production targets. Synthetic labels are balanced by construction and do not represent field prevalence. The 12-case optional model check sees neutral authorization metadata one time per case and no note text.
