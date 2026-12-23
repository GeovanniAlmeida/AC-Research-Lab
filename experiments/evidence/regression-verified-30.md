# Verified regression — round 30
Actual container execution: Linux, Python 3.13.5. Each directory executed separately with python -m unittest -v test_recovery (01–05), test_receiver (06), test_fixed.FixedTests (07).

| Version | Tests | Seconds | Exit |
|---|---:|---:|---:|
|01|3|0.509|0|
|02|4|0.119|0|
|03|6|0.184|0|
|04|7|0.234|0|
|05|8|0.698|0|
|06|5|0.503|0|
|07|7|0.087|0|

All suites reported OK. All 17 printed Git blob SHA-1 values matched the fetched regression_manifest.json by comparison. Total 40 tests, 2.334 seconds summed unittest durations. Synthetic data only. This is a new verified run, not retroactive certification of earlier reports lacking independently verifiable execution records. Automated manifest enforcement, independent custody and production integration remain pending. No production changes.
