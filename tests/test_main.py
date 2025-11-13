import json
from src.main import load_orders, compute_summary, main


def test_load_orders(tmp_path):
    p = tmp_path / "orders.csv"
    p.write_text("order_id,customer_id,customer_name,total\n1,C1,A,10\n2,C2,B,20\n")
    orders = load_orders(str(p))
    assert len(orders) == 2
    assert orders[0]['total'] == 10.0


def test_compute_summary():
    orders = [
        {'order_id': '1', 'customer_id': 'C1', 'customer_name': 'A', 'total': 10.0},
        {'order_id': '2', 'customer_id': 'C1', 'customer_name': 'A', 'total': 30.0},
        {'order_id': '3', 'customer_id': 'C2', 'customer_name': 'B', 'total': 20.0},
    ]
    s = compute_summary(orders)
    assert s['total_orders'] == 3
    assert s['total_value'] == 60.0
    assert round(s['avg_order_value'], 6) == 20.0
    assert s['top_customers'][0]['name'] == 'A'
    assert s['top_customers'][0]['total'] == 40.0


def test_cli_summary(tmp_path, capsys):
    csvp = tmp_path / "orders.csv"
    csvp.write_text("order_id,customer_id,customer_name,total\n1,C1,A,100\n2,C2,B,200\n")
    outp = tmp_path / "out.json"
    main(['summary', '--input', str(csvp), '--output', str(outp)])
    assert outp.exists()
    data = json.loads(outp.read_text())
    assert data['total_orders'] == 2
