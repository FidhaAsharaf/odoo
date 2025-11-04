from odoo import api, fields, models
from odoo.exceptions import ValidationError

class ProductReplenish(models.Model):
    _inherit = 'product.product'
    min_threshold=fields.Integer(string="minimum threshold",required=True,default=0)
    qty_to_order=fields.Integer(string="Quantity to order",required=True,default=0)
    production_delay = fields.Integer(string="Production Delay",required=True,default=0)

    def action_replenish(self):
        manufacture_route=self.env.ref('mrp.route_warehouse0_manufacture')
        buy_route=self.env.ref('purchase_stock.route_warehouse0_buy')
        products=self.search([('min_threshold','>',0)])
        for product in products:
            if product.qty_available < product.min_threshold and manufacture_route in product.route_ids and buy_route in product.route_ids:
                vendors=product.seller_ids.sorted('delay')
                if vendors:
                    vendor=vendors[0]
                    vendor_delay=vendor.delay
                    print('vendor: ',vendor)
                    print('vendor_delay:',vendor_delay)
                    print(product.production_delay < vendor_delay)
                    if product.production_delay < vendor_delay:
                        self.env['mrp.production'].create({
                            'product_id': product.id,
                            'product_qty': product.qty_to_order,
                        })
                        print('mo created')
                    else:
                        self.env['purchase.order'].create({
                            'partner_id': vendor.partner_id.id,
                            'order_line': [
                                fields.Command.create({
                                    'name': product.name,
                                    'product_id': product.id,
                                    'product_qty': product.qty_to_order,
                                    'product_uom': product.uom_id.id,
                                    'price_unit': product.standard_price,
                                }),
                            ]
                        })
                        print('po created')









