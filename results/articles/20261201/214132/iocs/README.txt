TIC indicator package: articles run of 2026-12-01
Marking: TLP:GREEN

This run names 497 indicators: 470 new and 27 seen in earlier runs.
428 still need loading. 0 went stale since the last run. 0 are withheld by the never-block list.
IP addresses, domains and URLs expire 90 days after a report last named them, file hashes after 365 days.

WARNING: the never-block list (config/ioc_never_block.txt) is empty. Add the bank's own domains and address
ranges and key partners before anyone loads blocklist.csv.

FOR THE SOC: for_soc/ (live values, internal only)
  sentinel_import.json   428 new or renewed indicators. Sentinel: Threat intelligence > Import > Import using a file
                         > JSON. Each one expires by itself through its valid_until date.
  elastic_import.ndjson  The same indicators, except IP ranges. Kibana: Upload a file, into an index such as tic-iocs-<date>,
                         then point an indicator match rule at tic-iocs-*. Filter on tic.valid_until to honour expiry.
  blocklist.csv          The complete current list (992): high-confidence IPs, domains, URLs and hashes across all runs,
                         with stale ones removed. Replace the previous list; do not append.
  hunt_queries.txt       Searches for 'were we already hit by this?', for Sentinel and Kibana.
  iocs.csv               Every indicator of this run with its status, reports and suggested use:
                         block = strong evidence, suitable for blocking; detect = alert only; hunt = search for it;
                         review = on the never-block list, so a person should look at why a report names it.

If a run's files were not imported, import that run's folder too. Importing a file twice is safe in Sentinel, which
updates the indicator; in Elastic it adds copies. blocklist.csv is always complete.

FOR PEER BANKS: for_peers/ (attach to the email together with articles.pdf)
  iocs_defanged.csv      Every indicator except withheld ones, defanged so it is safe in an email. No internal context.
  iocs.stix.json         Standard STIX 2.1 bundle of the IPs, domains, URLs, hashes and emails. STIX patterns need live
                         values, so a mail filter may hold it back; if so, send the CSV and PDF alone.
