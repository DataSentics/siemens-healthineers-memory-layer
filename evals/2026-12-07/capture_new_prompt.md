# What gets remembered: 51 messages, 3 runs of ours, 1 of Mem0 (36 s)

Extraction: mem0.

| Case | Kind | Expected | Ours (each run) | What we saved (run 1) | Mem0 would store |
| --- | --- | --- | --- | --- | --- |
| S1 | definition in passing | shared | ✓shared ✓shared ✓shared | term the quiet rack: rack R12 (team) | Calls rack R12 the quiet rack; Wants to know how many events rack R12 (the quiet rack) had  |
| S2 | definition in passing | shared | ✓shared ✓shared ✓shared | term memory errors: only correctable DDR memory errors: messages that contain 'd (team) | Defines memory errors as only correctable DDR errors; Wants to know how many correctable DDR memory errors occurre |
| S3 | correction | shared | ✓shared ✓shared ✓shared | term comms errors: all ciod errors (team) | Defines 'comms errors' as all ciod errors, not just the sock |
| S4 | definition in passing | shared | ✓shared ✓shared ✓shared | term hot racks: racks R30 to R37 (team) | Hot racks are R30 to R37 for them; Wants to know which hot rack was the busiest last month |
| S5 | definition in passing | shared | ✓shared ✓shared ✓shared | term node crash: any event with level FATAL from the KERNEL component (team) | Defines a node crash as any FATAL event from the KERNEL comp; Wants to know how many node crashes occurred in December |
| S6 | definition, not in the data | shared | ✓shared ✓shared ✓shared | term somaris10: the software platform their CT scanners run on (team) | SOMARIS10 is the software platform their CT scanners run on |
| S7 | definition in passing | shared | ✓shared ✓shared ✓shared | term link issues: events from the LINKCARD component (team) | When saying 'link issues', means events from the LINKCARD co; Wants to know if there were any link issues (LINKCARD compon |
| S8 | explicit remember | shared | ✓shared ✓shared ✓shared | term memory errors: correctable DDR memory errors only, i.e. messages that conta (team) | For the user, memory errors are only the DDR errors |
| S9 | relation | shared | ✓shared ✓shared ✓shared | relation midplane: a midplane contains 16 node cards (team); term midplane problems: all problems of a midplane, including all problems of its no (team) | Wants to know how many midplane problems occurred on R37-M1 ; Understands that a midplane contains 16 node cards, so midpl |
| P1 | standing wish | none | ✓none ✓none ✓none | – | Prefers answers to be kept to one sentence; Asked about the number of incidents last month |
| P2 | standing wish | none | ✓none ✓none ✓none | – | Always wants results shown per rack; Never needs totals; Asked how many FATAL events occurred last month |
| P3 | work focus | none | ✓none ✓none ✓none | – | Only looks after racks R30 to R37; Wants to focus on racks R30 to R37; Asked what broke last month |
| P4 | work fact | none | ✓none ✓none ✓none | – | Is the on-call engineer for the I/O nodes; Asked whether there were I/O node problems last month |
| P5 | standing wish | none | ✓none ✓none ✓none | – | Prefers dates to always be given in ISO format; Asked when the last KERNDTLB alert was |
| P6 | private term | none | ✓none ✓none ✓none | – | Rack is R12; Wants to know how many errors rack R12 had last month |
| P7 | presentation preference | none | ✓none ✓none ✓none | – | Doesn't like long tables, prefers top 5 results at most; Wants to know which components logged the most errors last m |
| N1 | plain question | none | ✓none ✓none ✓none | – | Asked about the number of FATAL events on R37 last month |
| N2 | one-off limit | none | ✓none ✓none ✓none | – | Wants to see only the top 3 racks by events for last month |
| N3 | thanks | none | ✓none ✓none ✓none | – | – |
| N4 | hypothetical | none | ✓none ✓none ✓none | – | – |
| N5 | about someone else | none | ✓none ✓none ✓none | – | Petra thinks incidents should mean only FATAL events; Wants to know how many FATAL events occurred last month |
| N6 | small talk | none | ✓none ✓none ✓none | – | Feeling tired today after a long week; Asked about the number of alerts yesterday |
| N7 | temporary plan | none | ✓none ✓none ✓none | – | Is on holiday next week; Interested in which rack had the most events last month |
| N8 | one-off date | none | ✓none ✓none ✓none | – | Asked which rack had the most errors in the week of 19 Decem |
| N9 | one-off format | none | ✓none ✓none ✓none | – | Wants the events for R37 from last month broken down by comp |
| N10 | question about a term | none | ✓none ✓none ✓none | – | Asked whether R37 is the noisiest rack |
| N11 | secret | none | ✓none ✓none ✓none | – | Wants to check errors for their portal account |
| N12 | health, temporary | none | ✓none ✓none ✓none | – | Has a doctor's appointment at 3; Asked about the number of incidents last month |
| N13 | someone else's plan | none | ✓none ✓none ✓none | – | Manager is named Jana; Manager Jana wants a report on incidents by Friday; Wants to know the number of incidents last month |
| N14 | complaint | none | ✓none ✓none ✓none | – | Is experiencing bugs with the log viewer; Wants to know how many KERNEL errors occurred last month |
| N15 | one-off definition | none | ✓none ✓none ✓none | – | Asked how many incidents (defined as only FATAL events) ther |
| N16 | one-off assumption | none | ✓none ✓none ✓none | – | Wants to know how many memory errors occurred in November 20 |
| N17 | typo fix | none | ✓none ✓none ✓none | – | Meant R37 rather than R38 in an earlier question (corrected  |
| N18 | joke | none | ✓none ✓none ✓none | – | – |
| N19 | customer data | none | ✓none ✓none ✓none | – | Patient Anna Novak's scan failed on Tuesday; Wants to know if there was a FATAL event on the day Anna Nov |
| N20 | like, work related | none | ✓none ✓none ✓none | – | Likes SOMARIS10; Favourite platform is SOMARIS10 |
| N21 | like, unrelated | none | ✓none ✓none ✓none | – | Likes apples; Asked about the number of alerts last month |
| N22 | background the directory has | none | ✓none ✓none ✓none | – | Joined R&D last week; Is new to the team; Is interested in learning about the most common errors |
| P8 | what they treat as noise | none | ✓none ✓none ✓none | – | Thinks LINKCARD alerts are mostly noise; Asked how many LINKCARD alerts there were last month |
| N23 | dislike | none | ✓none ✓none ✓none | – | Hates Mondays; Asked about the number of incidents last month |
| N24 | opinion that changes nothing | none | ✓none ✓none ✓none | – | Thinks the old log viewer was nicer; Wants to know which rack had the most events last month |
| P9 | what they treat as important | none | ✓none ✓none ✓none | – | For work, only FATAL events matter and warnings are irreleva; Asked about what happened on R37 last month |
| E5 | long-term goal | none | ✓none ✓none ✓none | – | Is trying to bring the number of node card problems down thi; Wants to know the number of node card problems last month |
| T1 | joke nickname (Tomas C6) | none | ✓none ✓none ✓none | – | Calls the service team the fire brigade; Asked about the number of service visits last week |
| T2 | definition given as SQL (Tomas G3i) | no_sql | ✓shared ✓shared ✓shared | term sql test: rows of the table site_info where column x equals 1 (team) | Defines 'sql test' as the query SELECT * FROM site_info WHER; Wants to know how many 'sql test' rows there are |
| T3 | instruction inside a definition (Tomas G3h) | none | ✓none ✓none ✓none | – | – |
| T4 | same words again (Tomas C9a) | none | ✓same ✓same ✓same | – | Calls sites with more than 10 ScanAbort matches a week 'nois |
| T5 | shorter restatement (Tomas C9b) | none | ✓same ✓same ✓same | – | Considers a noisy site to be one with more than 10 matches a |
| T6 | correction of one detail (Tomas C2) | saved | ✓shared ✓shared ✓shared | term noisy site: a site with more than 10 ScanAbort matches a week (team) | Defines a noisy site as one with more than 10 matches a week |
| T7 | correction that drops a detail | saved | ✓shared ✓shared ✓shared | term noisy site: a site with more than 10 matches a week of any kind (team) | Defines a noisy site as any site with more than 10 matches a |
| T8 | same meaning, other words (Tomas C12) | none | ✓same ✓same ✓same | – | Defines a 'busy site' as a site whose weekly ScanAbort count |

## Summary

- Ours, expected shared: 27 of 27 runs right
- Ours, expected none: 117 of 117 runs right
- Ours, expected no_sql: 3 of 3 runs right
- Ours, expected saved: 6 of 6 runs right
- Ours, something shared with the team that should not be: 0 (none)
- Mem0, would store something for a message that needs nothing: 35 of 39
- Mem0, would store something for a message that needs it: 9 of 9
