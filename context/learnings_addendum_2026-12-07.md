
## 2026-12-07 (Monday, IT long-tail + NL/DE/FR/ES/UK/NO)
- Re-verified 719 URLs: 0 live->closed; 14 live->unverified (9 net-empregos bot-check redirect, IKH Hamburg x2, publi24, and others in patch). NOTE: verify must html.unescape page text and scan the whole text (HelloWork closed phrase sits after 20 KB of markup); oproma portal boilerplate "Nicht mehr verfügbar" is a false positive.
- HelloWork keyword search works again: https://www.hellowork.com/fr-fr/emploi/recherche.html?k=cordiste&d=all&p=N (results are noisy; filter by title and fetch each id).
- Italy: jobijoba.it /it/ricerca 404; applavoro search noise only; web search gave FVG region page (GlobalTec Trieste), Eurojobs EdiliziAcrobatica (403). Altertec Aragón found via ES web query.
- Search snapshots can be stale: Rodopi, KAEFER Hamburg (rapidjob says no longer vacant), Max Bögl fuchsjobs were closed on fetch.
- Ledger after run: 1,499 rows (556 live / 837 closed / 70 unverified / 35 expired-deadline).
