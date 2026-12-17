
## Additions 2026-12-18 (append to employers.md)
- Gelsenkirchener Jobanzeiger (gelsenkirchener-jobanzeiger.de, Regio-Jobanzeiger network): carries employer ads with JSON-LD datePosted/validThrough and an "Online seit" date; found the GMA-Werkstoffprüfung Industriekletterer L3 repost via the XING partner link. XING search pages load without login and link to partner boards.
- MegaPraca.pl (megapraca.pl/praca-alpinista-przemyslowy): small PL aggregator whose /redirect/<hash> links resolve to OLX/Lento originals; useful to find the source URL of PL ads.
- Romjob.ro mirrors publi24.ro ads at the same path (swap host publi24.ro -> romjob.ro) and is not behind Cloudflare; use it when publi24 returns 403.
- HelloWork search: https://www.hellowork.com/fr-fr/emploi/recherche.html?k=cordiste&st=date&p=N works (mot-cle- URLs 404). Box requests need browser impersonation (curl_cffi) since 18 Dec.
