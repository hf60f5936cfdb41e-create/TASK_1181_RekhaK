#!/usr/bin/env python3
"""
Order analysis CLI:
- `summary` command: computes total orders, average order value, top 3 customers by total_amount
- Accepts --input (CSV) and --output (JSON)
"""
import argparse
import csv
import json
from typing import List, Dict


def load_orders(path: str) -> List[Dict]:
    orders = []
    with open(path, newline='', encoding='utf-8') as fh:
        reader = csv.DictReader(fh)
        for r in reader:
            # Normalize fields
            r['order_id'] = r.get('order_id', '').strip()
            r['customer_id'] = r.get('customer_id', '').strip()
            r['customer_name'] = r.get('customer_name', '').strip()
            r['total'] = float(r.get('total', 0) or 0)
            orders.append(r)
    return orders


def compute_summary(orders: List[Dict]) -> Dict:
    total_orders = len(orders)
    total_value = sum(o['total'] for o in orders)
    avg_order_value = total_value / total_orders if total_orders else 0.0

    # aggregate by customer_id
    by_customer = {}
    for o in orders:
        cid = o['customer_id'] or o['customer_name']
        by_customer.setdefault(cid, {'name': o.get('customer_name') or cid, 'total': 0.0})
        by_customer[cid]['total'] += o['total']

    top_customers = sorted(by_customer.values(), key=lambda x: x['total'], reverse=True)[:3]

    return {
        'total_orders': total_orders,
        'total_value': total_value,
        'avg_order_value': avg_order_value,
        'top_customers': top_customers,
    }


def save_json(data: Dict, path: str) -> None:
    with open(path, 'w', encoding='utf-8') as fh:
        json.dump(data, fh, indent=2)


def main(argv=None):
    parser = argparse.ArgumentParser(prog='orders', description='Order analysis CLI')
    sub = parser.add_subparsers(dest='cmd', required=True)

    p = sub.add_parser('summary', help='Summary of orders')
    p.add_argument('--input', '-i', required=True, help='Input CSV file')
    p.add_argument('--output', '-o', required=True, help='Output JSON file')

    args = parser.parse_args(argv)

    if args.cmd == 'summary':
        orders = load_orders(args.input)
        summary = compute_summary(orders)
        save_json(summary, args.output)
        print(f"Loaded {len(orders)} orders. Summary saved to {args.output}")


if __name__ == '__main__':
    main()
