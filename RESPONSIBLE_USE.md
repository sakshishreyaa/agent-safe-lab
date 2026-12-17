# Responsible use and limits

This is a closed, local research simulator. Do not use it to probe real agents, external services, user accounts, or confidential tool outputs. The default executor cannot access real data, tools, files or networks; it records only in-memory fixture receipts. The optional probe talks only to loopback Ollama and uses neutral synthetic metadata. No reusable attack payloads, evasion procedures or attack loops are included.

The strict policy validates exactly one operation/resource pair in an immutable caller-supplied snapshot. It does not solve identity, delegation, persistent replay, races, production ACL drift, tenant separation, revocation during a transaction, the provenance of the grant, or safe handling of tool data itself. Its guarantee applies only to calls through the simulator's mediated entry point. Do not label this proof of deployed AI safety or use it as a production control. Publish or assign legal licensing only after owner review.
