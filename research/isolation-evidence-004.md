# Isolation evidence 004
Run: https://github.com/GeovanniAlmeida/AC-Research-Lab/actions/runs/51391654926
Commit: 3947d35123d14634caa0f3eca0b9d1a61643c15b
Observed PASS: non-root, loopback only, root write denied. Build context 803.79 kB (not image size). Image SHA256 8770aaf0c1c4c2f468745246db40efb039eeebcc4cc7ff1be3c329dd4b2faa55.
Baseline regression run 51391654739 successful.
Previous blockers: unprivileged uid_map denied; no preinstalled candidate Docker image. Preserve both experiments.
Remaining gates: actual outbound connection negative control; host fixture confidentiality; writable authorized scratch; effective capabilities and no-new-privileges inspection; resource enforcement; cleanup verification; Windows/Android; vulnerability and license review. No production integration or general sandbox security claim.
