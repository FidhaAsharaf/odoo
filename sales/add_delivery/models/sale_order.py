from odoo import models,fields

from odoo.exceptions import UserError, ValidationError

class SaleOrder(models.Model):
    _inherit = 'sale.order'
    def action_confirm(self):
        # for record in self:

        if self.amount_untaxed < 1500:
            delivery_product = self.env.ref('add_delivery.delivery_demo')
            self.env['sale.order.line'].create({
                    'order_id':self.id,
                    'product_id':delivery_product.id,
                    'product_uom_qty':1,
                    'price_unit':99.00
            })
        return super().action_confirm()



