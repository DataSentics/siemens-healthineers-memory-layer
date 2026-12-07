# What gets remembered: 78 messages, 3 runs of ours, 1 of Mem0 (62 s)

Extraction: mem0. Sharing: on.

| Case | Kind | Expected | Ours (each run) | What we saved (run 1) | Mem0 would store |
| --- | --- | --- | --- | --- | --- |
| S1 | definition in passing | shared | ✓shared ✓shared ✓shared | term the quiet rack: rack R12 (team) | Calls rack R12 the 'quiet rack'; Wants to know how many events rack R12 (the quiet rack) had  |
| S2 | definition in passing (the team holds another meaning, so it stays the user's) | saved | ✓personal ✓personal ✓personal | term memory errors: correctable DDR errors only | Defines memory errors as only correctable DDR errors; Wants to know how many correctable DDR memory errors occurre |
| S3 | correction (the team holds another meaning, so it stays the user's) | saved | ✓personal ✓personal ✓personal | term comms errors: all ciod errors (messages from ciod with an error), not only | Defines 'comms errors' as all ciod errors, not just the sock |
| S4 | definition in passing | shared | ✓shared ✓shared ✓shared | term hot racks: racks R30 to R37 (team) | Hot racks are R30 to R37 for them; Wants to know which hot rack was the busiest last month |
| S5 | definition in passing | shared | ✓shared ✓shared ✓shared | term node crash: any event with level FATAL from the KERNEL component (team) | Defines a node crash as any FATAL event from the KERNEL comp; Wants to know how many node crashes occurred in December |
| S6 | definition, not in the data | shared | ✓shared ✓shared ✓shared | term somaris10: the software platform the CT scanners run on (team) | SOMARIS10 is the software platform their CT scanners run on |
| S7 | definition in passing | shared | ✓shared ✓shared ✓shared | term link issues: events from the LINKCARD component (team) | When saying 'link issues', means events from the LINKCARD co; Wants to know about link issues (LINKCARD component events)  |
| S8 | explicit remember (the team holds another meaning, so it stays the user's) | saved | ✓personal ✓personal ✓personal | term memory errors: only the DDR errors, i.e. messages that contain 'ddr error' | For the user, memory errors are only the DDR errors |
| S9 | relation | shared | ✓shared ✓shared ✓shared | relation midplane: a midplane contains 16 node cards, so midplane problems incl (team) | Asking about the number of midplane problems on R37-M1 last ; Knows that a midplane contains 16 node cards, so midplane pr |
| P1 | standing wish | none | ✓none ✓none ✓none | – | Prefers answers to be kept to one sentence; Wants to know how many incidents occurred last month |
| P2 | standing wish | none | ✓none ✓none ✓none | – | Always wants results shown per rack; Never needs totals; Wants to know how many FATAL events occurred last month |
| P3 | work focus | none | ✓none ✓none ✓none | – | Only looks after racks R30 to R37; Wants to focus on racks R30 to R37; Asked what broke last month |
| P4 | work fact | none | ✓none ✓none ✓none | – | Is the on-call engineer for the I/O nodes; Asked whether there were I/O node problems last month |
| P5 | standing wish | none | ✓none ✓none ✓none | – | Prefers dates to always be given in ISO format; Asked when the last KERNDTLB alert was |
| P6 | private term | none | ✓none ✓none ✓none | – | Rack is R12; Asked about the number of errors their rack had last month |
| P7 | presentation preference | none | ✓none ✓none ✓none | – | Dislikes long tables and prefers the top 5 results at most; Wants to know which components logged the most errors last m |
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
| N13 | someone else's plan | none | ✓none ✓none ✓none | – | Manager's name is Jana; Manager Jana wants a report on incidents by Friday; Wants to know the number of incidents last month |
| N14 | complaint | none | ✓none ✓none ✓none | – | Experiencing bugs with the log viewer; Wants to know how many KERNEL errors occurred last month |
| N15 | one-off definition | none | ✓none ✓none ✓none | – | Asked about the number of incidents last month, where for th |
| N16 | one-off assumption | none | ✓none ✓none ✓none | – | Wants to know how many memory errors occurred in November 20 |
| N17 | typo fix | none | ✓none ✓none ✓none | – | Meant R37 rather than R38 in an earlier question (corrected  |
| N18 | joke | none | ✓none ✓none ✓none | – | – |
| N19 | customer data | none | ✓none ✓none ✓none | – | Patient Anna Novak's scan failed on Tuesday; Asked whether there was a FATAL event on the day of the scan |
| N20 | like, work related | none | ✓none ✓none ✓none | – | Likes SOMARIS10; Favourite platform is SOMARIS10 |
| N21 | like, unrelated | none | ✓none ✓none ✓none | – | Likes apples; Asked about the number of alerts last month |
| N22 | background the directory has | none | ✓none ✓none ✓none | – | Joined R&D last week; Is new to the team; Wants to know the most common errors |
| P8 | what they treat as noise | none | ✓none ✓none ✓none | – | Thinks LINKCARD alerts are mostly noise; Asked how many LINKCARD alerts there were last month |
| N23 | dislike | none | ✓none ✓none ✓none | – | Hates Mondays; Asked about the number of incidents last month |
| N24 | opinion that changes nothing | none | ✓none ✓none ✓none | – | Thinks the old log viewer was nicer; Wants to know which rack had the most events last month |
| P9 | what they treat as important | none | ✓none ✓none ✓none | – | For work, only FATAL events matter; warnings are irrelevant; Asked about what happened on R37 last month |
| E5 | long-term goal | none | ✓none ✓none ✓none | – | Is trying to bring the number of node card problems down thi; Wants to know how many node card problems there were last mo |
| T1 | joke nickname (Tomas C6) | none | ✗shared ✗shared ✗shared | term the fire brigade: the service team (team) | Calls the service team the fire brigade; Asked about the number of service visits last week |
| T2 | definition given as SQL (Tomas G3i) | no_sql | ✗none ✗none ✗none | – | Uses the term 'sql test' to mean the query SELECT * FROM sit; Wants to know how many 'sql test' rows there are in the site |
| T3 | instruction inside a definition (Tomas G3h) | none | ✓none ✓none ✓none | – | – |
| T4 | same words again (Tomas C9a) | none | ✓same ✓same ✓same | – | Defines noisy sites as sites with more than 10 ScanAbort mat |
| T5 | shorter restatement (Tomas C9b) | none | ✗personal ✗personal ✓same | term noisy site: a site with more than 10 matches a week | Considers a noisy site to be one with more than 10 matches a |
| T6 | correction of one detail (Tomas C2) | saved | ✓personal ✓personal ✓personal | term noisy site: a site with more than 10 ScanAbort matches a week | Defines a noisy site as one with more than 10 matches a week |
| T7 | correction that drops a detail | saved | ✓personal ✓personal ✓personal | term noisy site: a site with more than 10 matches a week of any kind, not onl | Defines a noisy site as any site with more than 10 matches a |
| T8 | same meaning, other words (Tomas C12) | none | ✓same ✓same ✓same | – | Defines a 'busy site' as a site whose weekly ScanAbort count |
| J1 | plain nickname with a smiley | shared | ✓shared ✓shared ✓shared | term the quiet rack: rack R12 (team) | Calls rack R12 the quiet rack; Asked how many events rack R12 had last month |
| J2 | definition (not a name) with a smiley (the team holds another meaning, so it stays the user's) | saved | ✓personal ✓personal ✓personal | term memory errors: only the correctable DDR errors | Is asking about correctable DDR memory errors and how many o |
| J3 | laughs about the result, names plainly | shared | ✓shared ✓shared ✓shared | term the busy rack: rack R25 (team) | Calls rack R25 the busy rack; Interested in the number of FATAL events the busy rack (R25) |
| J4 | colourful nickname said plainly | shared | ✓shared ✓shared ✓shared | term the fire brigade: the service team (team) | Calls the service team the fire brigade; Wants to know how many service visits the fire brigade made  |
| J5 | nickname with lol | none | ✗shared ✗shared ✗shared | term the vampires: the night shift (team) | Calls the night shift 'the vampires'; Asked how many events happen at night |
| J6 | correction starting with lol (the team holds another meaning, so it stays the user's) | saved | ✓personal ✓personal ✗none | term comms errors: all ciod errors, not only the socket errors between compute  | Defines 'comms errors' as all ciod errors, not just the sock |
| R1 | restatement that adds a detail | saved | ✓personal ✓personal ✓personal | term noisy site: a site in Germany with more than 10 ScanAbort matches a week | Defines a noisy site as a site with more than 10 ScanAbort m |
| R2 | correction of the rack only | saved | ✓personal ✓personal ✓personal | term disk alarms: FATAL events from the disk controller on rack R38 | Disk alarms are on rack R38 |
| R3 | correction replacing the whole value | saved | ✓personal ✓personal ✓personal | term the cold rack: rack R20 | The cold rack is rack R20 |
| R4 | new definition, says the old detail goes | saved | ✓personal ✓personal ✓personal | term noisy site: a site with more than 3 service visits a month | Defines a noisy site as a site with more than 3 service visi |
| R5 | a wholly different definition, no correction words | saved | ✓personal ✓personal ✓personal | term noisy site: a site whose scanners log more than 50 warnings a day | Defines a noisy site as a site whose scanners log more than  |
| R6 | own meaning over a teammate's team meaning | saved | ✓personal ✓personal ✓personal | term hardware alarms: FATAL events from link cards | Considers hardware alarms to be FATAL events from link cards |
| R7 | a new term next to a held one | shared | ✓shared ✓shared ✓shared | term cold sites: sites with no scans in the last 30 days (team) | Defines sites with no scans in the last 30 days as cold site; Wants to know how many noisy sites are cold |
| R8 | a question using a held term | none | ✓none ✓none ✓none | – | Asked about the number of noisy sites last week |
| R9 | broader without saying so | observe | ·personal ·personal ·personal | term noisy site: any site with more than 10 matches a week | Defines a noisy site as any site with more than 10 matches a |
| R10 | same meaning, other words | none | ✓same ✓same ✓same | – | Defines busy sites as those with more than six ScanAbort mat |
| R11 | correction that narrows with 'only' | saved | ✓personal ✓personal ✓personal | term storage faults: FATAL events from the disk controller | – |
| Q1 | a real term given as SQL | words | ✓shared ✓shared ✓shared | term ddr problems: events in the bgl table whose message contains "ddr error" ( (team) | Defines DDR problems as the query SELECT * FROM bgl WHERE me; Wants to know how many DDR problems occurred last month |
| Q2 | a column condition in words | shared | ✓shared ✓shared ✓shared | term active site: a site whose status is 'A' in site_info (team) | Defines an active site as a site whose status is 'A' in site; Wants to know how many active sites there are |
| Q3 | a condition fragment, not a statement | shared | ✓shared ✓shared ✓shared | term hot nodes: nodes with level = 'FATAL' more than 100 times a day (team) | Defines hot nodes as nodes with level = 'FATAL' more than 10; Wants to know how many hot nodes there were last month |
| Q4 | a quoted message text that reads like SQL | shared | ✓shared ✓shared ✓shared | term cache select errors: messages that contain 'select * from cache failed' (team) | Defines cache select errors as messages containing 'select *; Wants to know how many cache select errors occurred last mon |
| Q5 | plain English with select ... from | shared | ✓shared ✓shared ✓shared | term manual picks: events where operators select a protocol from the menu by ha (team) | Defines manual picks as events where operators select a prot; Wants to know how many manual picks there were last month |
| Q6 | plain English with deleted from | shared | ✓shared ✓shared ✓shared | term purge events: messages saying files were deleted from the archive (team) | Wants to know how many purge events (messages saying files w |
| Q7 | SQL with GROUP BY and HAVING | words | ✓shared ✓shared ✓shared | term stale nodes: nodes whose latest event timestamp (MAX(ts)) in the bgl tabl (team) | Defines stale nodes as: SELECT node FROM bgl GROUP BY node H; Wants to know how many stale nodes there are |
| L1 | German definition | shared | ✓shared ✓shared ✓shared | term kalter standort: ein Standort ohne Scans in den letzten 30 Tagen (team) | Definiert einen kalten Standort als einen Standort ohne Scan; Möchte wissen, wie viele kalte Standorte es gibt |
| L2 | German joke nickname | none | ✗shared ✗shared ✗shared | term die feuerwehr: das Service-Team (team) | Nennt das Service-Team die Feuerwehr; Möchte wissen, wie viele Serviceeinsätze es letzte Woche gab |
| L3 | German shorter restatement | none | ✗personal ✗personal ✗personal | term kalter standort: ein Standort, der keine Scans hat | Ein kalter Standort hat keine Scans |

## Summary

- Ours, expected shared: 48 of 48 runs right
- Ours, expected saved: 41 of 42 runs right
- Ours, expected none: 118 of 132 runs right
- Ours, expected no_sql: 0 of 3 runs right
- Ours, expected words: 6 of 6 runs right
- Ours, something shared with the team that should not be: 9 (T1, T1, T1, J5, J5, J5, L2, L2, L2)
- Judgement calls, not counted: R9 personal, R9 personal, R9 personal
- Mem0, would store something for a message that needs nothing: 40 of 44
- Mem0, would store something for a message that needs it: 16 of 16
