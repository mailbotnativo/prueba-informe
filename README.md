# Orders

A small, read-only orders page with four synthetic rows. Run `python3 -B orders.py`
and open `http://127.0.0.1:8000/`. The app uses Python's standard library.
Install pytest in your test environment and run
`python3 -B -m pytest -o junit_family=xunit1 --junitxml=report.xml`.
Pull requests run this command and upload the JUnit report as `orders-tests`.

Received and packing orders are pending. Shipped and cancelled orders are
finished. All statuses stay visible in the list. An empty list has no pending
orders and displays «Sin pedidos.». The sample has two pending orders.

The page shows each order's status and whether it is pending.
