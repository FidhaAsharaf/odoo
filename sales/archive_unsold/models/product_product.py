from odoo import models,fields,api
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta


class ProductProduct(models.Model):
    _inherit = 'product.product'
    def archive_unsold(self):
        ninety_days_before = datetime.now() - relativedelta(days=90)
        products = self.search([('active','=', True)])
        for product in products:
            sale_lines = self.env['sale.order.line'].search([('product_id','=',product.id),
                                                            ('order_id.state','=',['sale','done'])])

            if sale_lines:
                last_sale_line = max(sale_lines, key=lambda l: l.order_id.date_order)
                last_sale_date = last_sale_line.order_id.date_order
            else:
                last_sale_date = None
            if  not last_sale_date or last_sale_date < ninety_days_before:
                product.active=False
            else:
                product.active = True


