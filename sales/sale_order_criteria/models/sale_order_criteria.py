from odoo import models,fields
from odoo.tools import date_utils
from datetime import date,datetime
from dateutil.relativedelta import relativedelta
from odoo.exceptions import UserError, ValidationError

class SaleOrderCriteria(models.Model):
    _inherit = 'sale.order'
    def action_confirm(self):
        for record in self:
            if record.partner_id:
                confirmed_order = self.env['sale.order'].search([
                    ('partner_id','=',record.partner_id.id),
                    ('state', '=', 'sale'),
                    ('id', '!=', record.id),
                ])

                total_confirmed=len(confirmed_order)
                print(total_confirmed)

                confirmed_order_amount=confirmed_order.mapped('amount_total')
                total = sum(confirmed_order_amount)
                print(total)

                first_order_date=None
                first_order = self.env['sale.order'].search([
                    ('partner_id','=',record.partner_id.id),
                    ('state', '=', 'sale')],limit=1,order="date_order desc")
                print(first_order)
                if first_order:
                    first_order_date=first_order.date_order.date()

                today=date.today()
                print(today)
                six_months_ago= today - relativedelta(months=6)
                print(six_months_ago)

                print(total_confirmed,total)
                # print(not(total_confirmed >= 0),total > 10000,(first_order_date and not(first_order_date <= six_months_ago)))
                if total_confirmed >= 2 or total > 10000 :
                    return super().action_confirm()
                else:
                     raise ValidationError("customer must meet minimum criteria")

    # def action_confirm(self):
    #     for record in self:
    #         for l in record.order_line:
    #             selling_price = l.price_unit
    #             cost = l.product_id.standard_price
    #             if selling_price and cost:
    #                 margin = 0.15 * cost
    #                 print(selling_price,cost,margin)
    #                 if selling_price > margin:
    #                     return super().action_confirm()
    #                 else:
    #                     raise ValidationError("Cannot confirm order. Some items are sold below allowed margin.")
    #             else:
    #                 return super().action_confirm()
