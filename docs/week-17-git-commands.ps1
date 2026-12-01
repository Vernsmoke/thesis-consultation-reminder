# Week 17 reviewed commits created during the authorized completion run:
# 493cf96 fix(week17): close controlled UAT findings
# 8100c6a docs(week17): define UAT evaluation and handover
# 3d5fbce test(week17): preserve UAT evidence and final portfolio
# See `git log --oneline --decorate -8` for later reconciliation commits.

# The annotated milestone tag already exists and was pushed. Do not recreate,
# delete, or move it. These read-only commands verify the recorded release.
Set-Location 'C:\Users\Laure\Documents\ChatGPT\IPT'
git status --short
git show --no-patch --decorate v5.0.0
git ls-remote --tags origin v5.0.0
git ls-remote --tags origin 'v5.0.0^{}'
