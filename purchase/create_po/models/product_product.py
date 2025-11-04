from odoo import api, fields, models
from odoo.exceptions import ValidationError

class ProductRequest(models.Model):
    _inherit = 'product.product'
    min_threshold=fields.Integer(string="minimum threshold",required=True,default=0)
    qty_to_order=fields.Integer(string="Quantity to order",required=True,default=0)

    def action_create_po(self):
        print("hhhhh")
        # products = self.search([('min_threshold', '>', 0)])

        # print(products)
        # for product in products:
        for product in self.search([]):

            if product.qty_available < product.min_threshold:
                print(product)
                vendors = product.seller_ids.sorted(key='price')

                print('vendors:',vendors)
                if vendors:
                    vendor=vendors[0]
                    print(vendor)
                    self.env['purchase.order'].create({
                                'partner_id': vendor.partner_id.id,
                                'order_line': [
                                    fields.Command.create({
                                                            'name':product.name,
                                                        'product_id': product.id,
                                                          'product_qty': product.qty_to_order,
                                                           'product_uom': product.uom_id.id,
                                                           'price_unit': product.standard_price,
                                                           }),
                                ]
                            })




