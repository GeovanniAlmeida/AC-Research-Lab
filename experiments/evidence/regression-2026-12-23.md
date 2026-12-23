# Regressão local observada — 2026-12-23
Linux, Python 3.13.5, SQLite. Comandos em cada diretório: git hash-object recovery.py test_recovery.py; python -m unittest -v.

| Versão | Testes | Tempo | Hash recovery.py | Hash test_recovery.py |
|---|---|---|---|---|
|01|3/3|0.674 s|3874d69fff86862aabc4a47c7b3b63b9586381d9|66c462d85d1fd93ad89917fe0e99df8192b399d5|
|02|4/4|0.156 s|75117e0878886e36b31de681793a02f27f0deaf1|3b4600aaf10cf8a2a71dfbf889c4afb9343c4a36|
|03|6/6|0.257 s|3bdee856d1d4adbfee7ce9aa5f09a014acb718e4|8cfa1dde42bd2046a8480ca99ed99d1d5cdfb2f5|
|04|7/7|0.213 s|2e3f509ea285c18adc1a3c0e12ac75ffceef3cc3|f66d7b6cf76e00de38a9ab64ed75d403bc5da762|

Todas as suítes retornaram OK. Hashes correspondem aos blobs previamente consultados. Total 20 execuções, incluindo regressões repetidas. Base publicada até commit 68dba5f5e61c933f62e1cd42e43568d04b887913. Evidência local, não auditoria independente nem GitHub Actions. Não valida efeitos externos únicos, custódia independente, integração do coordenador ou segurança criptográfica. Ciclo 01 permanece parcial.
