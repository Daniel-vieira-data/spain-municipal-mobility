# Incidents

Real failures, with their proven cause and fix. Newest first.

## 1 January 2027: Spark read files that were not data

- **What happened:** "Real data check" failed on its first run with the sample: `CSV header does not conform to the schema`.
- **Cause:** `read_raw` read every file in the folder, including `sample/README.md`. An unfinished download (`.part`) would have been read too.
- **Fix:** read only the files that end in `_Viajes_municipios.csv.gz`.
- **What watches it:** `test_other_files_in_the_folder_are_ignored`, which failed before the fix.

## 1 January 2027: the ministry's server rejects GitHub

- **What happened:** the download answered 403 on GitHub, twice, and worked from a computer in Spain minutes before and after.
- **Cause:** not known. The server rejects GitHub's machines; the reason is not published in the answer.
- **Decision:** do not work around it. GitHub checks a small sample, and full days run on a personal computer.
