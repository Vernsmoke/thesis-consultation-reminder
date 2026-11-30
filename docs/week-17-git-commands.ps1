# Week 17 reviewed commits created during the authorized completion run:
# 493cf96 fix(week17): close controlled UAT findings
# 8100c6a docs(week17): define UAT evaluation and handover
# 3d5fbce test(week17): preserve UAT evidence and final portfolio
# See `git log --oneline --decorate -8` for later reconciliation commits.

# Run these release commands only after Laurence personally records an Accept or
# Accept with conditions decision and confirms the final reflection wording.
Set-Location 'C:\Users\Laure\Documents\ChatGPT\IPT'
git status --short
git tag -a v5.0.0 -m "Week 17: UAT documentation and final evaluation"
git push origin v5.0.0

# Verify the annotated tag without moving an existing milestone.
git ls-remote --tags origin v5.0.0
git ls-remote --tags origin 'v5.0.0^{}'
