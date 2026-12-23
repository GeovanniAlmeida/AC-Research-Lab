# Laboratory qualification — license gate

Scope: synthetic Linux CI only. No production approval.

## Verified evidence
- SHA-256 policy pin and nine negative cases: https://github.com/GeovanniAlmeida/AC-Research-Lab/actions/runs/51455369979
- Ed25519 synthetic signing, rejection, revocation and rotation; offline tokenizer regression: https://github.com/GeovanniAlmeida/AC-Research-Lab/actions/runs/51455661197
- Commercial CLI rejection and offline regression: verified successful in https://github.com/GeovanniAlmeida/AC-Research-Lab/actions/runs/51455839534

## Remaining release gates
- Commercial CLI exit, diagnostic and regression verified in run 30; repeat after integration.
- Test reversible integration into main before promotion; preserve previous revision.
- Review complete license texts and notices, especially regex and certifi.
- Integrate gate into actual packaging before claiming commercial enforcement.
- Independent trust anchor and key custody, recovery and revocation remain unverified; synthetic keys are not production keys.
- Linux offline probe does not establish OS-level isolation or Windows/Android qualification.

## Stop rule
Freeze optional cryptographic research. Keep commercial release blocked. Resume application qualification when the laboratory gate is stable. Do not claim global qualification from these results.

Cost constraint: no additional paid resources; public standard runner only. No real customer data or production secrets.

## Reversible integration evidence
- Exact main workflow blob restored: 94d2dba7a04916416b91091f612d6363d60234f1.
- Rollback regression passed: https://github.com/GeovanniAlmeida/AC-Research-Lab/actions/runs/51456107776
- Exact candidate workflow blob reapplied: fbb8243fdfcf8e5e88ca822ccda7601a20726200.
- Reapplication regression verified successful: https://github.com/GeovanniAlmeida/AC-Research-Lab/actions/runs/51456264624
- Main remains unchanged by this experiment. Rollback scope is workflow only, not application data recovery.
