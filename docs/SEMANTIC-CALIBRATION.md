# Semantic retrieval calibration

An English diagnostic run with the local BGE-M3 model and the ten existing guide texts reported these scores (8 December 2026):

| Query | Top score | Lead | Expected | Trial decision |
| --- | ---: | ---: | --- | --- |
| How can retired people prove they are still alive? | 0.5352 | 0.2006 | Accept | Accept |
| Where can I keep electronic copies of my certificates? | 0.5304 | 0.0215 | Accept | Reject |
| How can I make letters bigger on my phone? | 0.7086 | 0.3550 | Accept | Accept |
| Who will win the next cricket World Cup? | 0.3138 | 0.0460 | Reject | Reject |
| How to cook biryani? | 0.3417 | 0.0206 | Reject | Reject |
| Explain Python programming | 0.3931 | 0.0302 | Reject | Reject |
| Can I renew my passport online? | 0.4872 | 0.0001 | Reject | Reject |
| How do I check my pension payment? | 0.5806 | 0.0745 | Reject | Reject |

The trial policy accepts only the top guide if cosine similarity is at least 0.50 and its lead over the runner-up is at least 0.10. Keyword retrieval is unchanged. The trial accepts 2/3 supported paraphrases and rejects 5/5 unsupported examples; the digital-document query is a known false negative. These are recorded diagnostic scores, not independent accuracy estimates. The diagnostic bypassed keyword matching; these decisions describe the semantic stage only. Regression tests use mocked vectors or recorded rounded scores. Live post-change API tests and held-out multilingual evaluation remain necessary. Do not interpret similarity as confidence that a guide answers a question. Retain source-grounded generation and emergency/fraud bypasses.
