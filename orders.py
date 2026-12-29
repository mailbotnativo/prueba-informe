"""A small, read-only order list populated with synthetic orders."""

from dataclasses import dataclass
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Literal

Status = Literal["received", "packing", "shipped", "cancelled"]
STATUS_LABELS: dict[Status, str] = {
    "received": "Recibido",
    "packing": "En preparación",
    "shipped": "Enviado",
    "cancelled": "Cancelado",
}


@dataclass(frozen=True)
class Order:
    number: str
    status: Status


SAMPLE_ORDERS = (
    Order("ORD-101", "received"),
    Order("ORD-102", "packing"),
    Order("ORD-103", "shipped"),
    Order("ORD-104", "cancelled"),
)


def is_pending(order: Order) -> bool:
    return order.status in {"received", "packing"}


def render_orders(orders: tuple[Order, ...]) -> str:
    rows = []
    for order in orders:
        pending = "sí" if is_pending(order) else "no"
        rows.append(
            f"<tr><td>{escape(order.number)}</td>"
            f"<td>{STATUS_LABELS[order.status]}</td><td>{pending}</td></tr>"
        )
    contents = "\n".join(rows) if rows else '<tr><td colspan="3">Sin pedidos.</td></tr>'
    return (
        "<!doctype html>\n"
        '<html lang="es"><head><meta charset="utf-8"><title>Pedidos</title></head>\n'
        "<body><main><h1>Pedidos</h1>\n"
        "<table><thead><tr>"
        '<th scope="col">Número</th><th scope="col">Estado</th><th scope="col">Pendiente</th>'
        "</tr></thead>\n"
        f"<tbody>{contents}</tbody></table></main></body></html>\n"
    )


class OrdersHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path != "/":
            self.send_error(404)
            return
        body = render_orders(SAMPLE_ORDERS).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 8000), OrdersHandler) as server:
        server.serve_forever()
