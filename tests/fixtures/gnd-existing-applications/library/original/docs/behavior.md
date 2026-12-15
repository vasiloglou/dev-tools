# Library loans

Run `python src/library.py renew loan.json` or `python src/library.py summary loan.json`.
Use a nonempty string ID and two Boolean flags, as in
`{"id":"L7","overdue":false,"reserved":true}`.

A loan is current exactly when overdue is false. Renew a current loan by
printing `renewed` and its ID (exit 0). Otherwise print `denied overdue`
(exit 1). A reservation only affects summary, which prints the ID followed
by `reserved` or `unreserved` (exit 0). Neither command edits the loan.
Invalid loans produce `invalid loan` on stderr (exit 2).
Run `python tests/test_library.py` to exercise the commands.
