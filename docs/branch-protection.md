# Branch Protection Recommendations

The `main` branch should be protected with the following settings:

1. Require a pull request before merging.
2. Require at least one approving review.
3. Dismiss stale approvals when new commits are pushed.
4. Require status checks to pass before merging, including the gitleaks secret-scanning workflow.
5. Require branches to be up to date before merging.
6. Block force pushes to `main`.
7. Block deletion of the `main` branch.
8. Restrict who can push directly to `main`.
9. Require signed commits where practical.
10. Include administrators in branch-protection rules where possible.

These controls reduce the risk of unreviewed code, exposed secrets, and accidental history rewriting reaching the main branch.
