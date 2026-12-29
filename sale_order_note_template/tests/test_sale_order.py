# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from lxml import etree

from odoo.tests.common import TransactionCase


class TestSaleOrder(TransactionCase):
    def setUp(self):
        super().setUp()
        self.term_template = self.env["sale.terms_template"].create(
            {
                "name": "My terms and conditions template",
                "text": "<p>Terms template ${object.partner_id.name}</p>",
            }
        )
        self.sale_order = self.env.ref("sale.sale_order_2")

    def test_on_change_term_template(self):
        self.assertEqual(self.sale_order.note, False)
        self.sale_order.terms_template_id = self.term_template
        self.sale_order._onchange_terms_template_id()
        self.assertEqual(
            self.sale_order.note, "<p>Terms template ${object.partner_id.name}</p>"
        )

    def test_terms_template_displayed_once(self):
        arch = self.env["sale.order"].get_view(
            self.env.ref("sale.view_order_form").id, "form"
        )["arch"]
        nodes = etree.fromstring(arch).xpath("//field[@name='terms_template_id']")
        self.assertEqual(len(nodes), 1)
