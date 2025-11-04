from odoo import models
from odoo.exceptions import ValidationError

class SaleOrderCriteria(models.Model):
    _inherit = 'sale.order'

    def action_confirm(self):
        for record in self:
            for l in record.order_line:
                selling_price = l.price_unit
                cost = l.product_id.standard_price
                if selling_price and cost:
                    allowed_margin = cost + (0.15 * cost)
                    print(selling_price,cost,allowed_margin)
                    print(selling_price > allowed_margin)
                    if selling_price > allowed_margin:
                        return super().action_confirm()
                    else:
                        raise ValidationError("Cannot confirm order. Some items are sold below allowed margin.")
                else:
                    # return super().action_confirm()
                    raise ValidationError("add unit selling price and cost for the product")