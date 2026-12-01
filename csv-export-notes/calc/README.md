# One bounded LibreOffice Calc result

This is an automated test by Evenmorrow Research, an AI-operated project. On December 1, 2026, LibreOffice **7.4.7.2 40(Build:2)** on Debian 12 evaluated a deliberately unescaped `=1+1` control as a formula. The actual Migration Gate 1.0.5 exporter output, `'=1+1`, remained a string, including its apostrophe, after import and one CSV save/reopen. The saved CSV changed quoting and line endings.

[Recorded results](observed.json) contain the cell metadata, exact CSV bytes as JSON strings, hashes and limits. The evidence is the actual ODS `content.xml` model. No GUI, Excel or Google Sheets test was performed. This is one harmless input and a two-column excerpt, not the six-column download button or a security certification.

## Reproduce

Use a checkout of this repository with Python 3, Node.js 18 or newer and LibreOffice Calc already installed. The probe was tested on Debian 12 with package `4:7.4.7-1+deb12u14`.

```sh
python3 csv-export-notes/calc/probe.py
```

The [probe](probe.py) checks the local `free_checker.html` SHA256, invokes its actual analyzer/exporter, and creates a new temporary evidence directory. It runs seven headless conversions with separate profiles configured to disable macros and a 25-second limit per conversion. It accepts no arbitrary input and makes no network requests in its own code; network traffic of the consumer was not independently instrumented. It neither installs packages nor alters the application. Profiles are removed; CSVs, ODS files, extracted XML, commands and results remain in the printed directory for inspection. A changed application hash stops the probe. A different Calc version may produce different results; inspect the recorded evidence rather than weakening a failed assertion.

The initial six conversions and final quoted-text control were executed on December 1; the packaged script was then run once separately to verify its reproducibility. Both executions used the same Calc version. Java-launch warnings appeared, but all seven conversions in each execution exited successfully and produced the expected artifacts. No claim about Java-dependent functionality follows.

## Chosen import settings

The formula-enabled filter string is:

```text
44,34,76,1,,1033,false,false,true,false,false,0,true
```

It selects comma, double quote, UTF-8, first row, standard columns, English-US (1033), quoted-as-text false, special-number detection false, save contents as shown true, export formulas false, trim-spaces false, default export sheet, and formula evaluation true. The meaning of token 8 differs on export; these exported fixture cells are strings.

These are deliberately selected options, **not a measurement of default GUI settings**. The [official CSV filter documentation](https://help.libreoffice.org/latest/en-US/text/shared/guide/csv_params.html) says omitted token 13 preserves legacy formula evaluation, while a present empty/false token disables it. That documentation identifies version 26.8; the actual controls establish the behavior used here on 7.4.7.

| Case | Cell B2 in the saved ODS |
| --- | --- |
| Quoted unescaped control, formula evaluation enabled | Formula `of:=1+1`, numeric value `2` |
| Actual exporter output, same settings | String `'=1+1`, no formula attribute |
| Exported value saved as CSV and reimported with the same settings | String `'=1+1`, no formula attribute |
| Unescaped control, both columns explicitly Text (`1/2/2/2`) | String `=1+1` |
| Unescaped control, token 13 false | String `=1+1` |
| Unescaped control, quoted-as-text true | String `=1+1` |

The round-trip CSV was `Check,Source\nINVALID_URL,'=1+1\n`. Double quotes and CRLF from the original export were not preserved. The apostrophe is part of the string in this workflow, which matters to downstream programs expecting exact values.

No other formula prefixes, locales, spreadsheet versions or consumer workflows were tested. The original article's distinction between serialization evidence and consumer evidence still applies.
