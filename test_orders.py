import unittest

from orders import Order, SAMPLE_ORDERS, is_pending, render_orders


class OrdersTest(unittest.TestCase):
    def test_received_and_packing_orders_are_pending(self):
        for status in ("received", "packing"):
            with self.subTest(status=status):
                self.assertTrue(is_pending(Order("ORD-1", status)))

    def test_shipped_and_cancelled_orders_are_not_pending(self):
        for status in ("shipped", "cancelled"):
            with self.subTest(status=status):
                self.assertFalse(is_pending(Order("ORD-1", status)))

    def test_list_retains_both_pending_and_finished_orders(self):
        page = render_orders(SAMPLE_ORDERS)

        self.assertIn("Pedidos", page)
        self.assertEqual(page.count("<tr><td>"), 4)
        self.assertIn("<td>ORD-101</td><td>Recibido</td><td>sí</td>", page)
        self.assertIn("<td>ORD-102</td><td>En preparación</td><td>sí</td>", page)
        self.assertIn("<td>ORD-103</td><td>Enviado</td><td>no</td>", page)
        self.assertIn("<td>ORD-104</td><td>Cancelado</td><td>no</td>", page)

    def test_empty_list_shows_the_empty_message(self):
        page = render_orders(())

        self.assertIn("Sin pedidos.", page)
        self.assertNotIn("<td>sí</td>", page)
