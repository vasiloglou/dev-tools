|ID|Input|Expected observation|
|---|---|---|
|B1|Ada enrolled and on shift|GND accepts and publishes exactly Ada's entry.|
|B2|Ask the roster about Ada|One typed person input and exact Boolean result. Only a true observation contributes a row.|
|B3|Switch only Ada's roster membership off, then independently remove enrollment with membership true|Exit 1, failed roster or enrollment condition respectively, no published entry. Restore the roster to reproduce admission.|
|B4|Omit provider, omit person, omit roster source, raise while reading, or return integer 1|Distinct unavailable diagnostics, no transition or entry.|
|B5|Complete native enrollment and empty entry set|Verify actual empty set, preserve verifier band and all verdicts, then run the real transition.|
|U1|Request all people from the membership provider with no person bound|Independent control incomplete, U1 unresolved.|
