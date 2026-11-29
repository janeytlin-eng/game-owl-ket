# Run479 attempt-001 — preserved failure record

- Workflow run: [46272473967](https://github.com/janeytlin-eng/game-owl-ket/actions/runs/46272473967)
- Artifact: [owl172-run479-triposr-mask-cleanup.zip](https://github.com/janeytlin-eng/game-owl-ket/actions/runs/46272473967/artifacts/15314299280)
- Result: preprocessing reached the corrected neutral-gray input, but a guard incorrectly treated isolated black eyes/claws as residual background. No model was generated in this attempt.
- Root cause: guard counted every near-black pixel instead of checking only edge-connected components.
- The guard was corrected before attempt-002; the failed artifact remains available independently at the run link above.
