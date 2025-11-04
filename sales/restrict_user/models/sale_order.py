from odoo import models,fields
from odoo.exceptions import ValidationError

class SaleOrder(models.Model):
    _inherit = 'sale.order'
    def action_confirm(self):
        for record in self:
            print(record.amount_total)

            print(record.user_id)
            user = self.env.user
            sale_leader = self.env['crm.team'].search([('user_id', '=', record.user_id.id)])
            limit = float(self.env['ir.config_parameter'].sudo().get_param('task1.limit'))
            allow_limit = bool(self.env['ir.config_parameter'].sudo().get_param('task1.allow_limit'))
            user_type = self.env['ir.config_parameter'].sudo().get_param('task1.sale_user_type')
            if allow_limit:
                if user_type == 'admin':
                    if not(user.has_group('sales_team.group_sale_manager')) and record.amount_total > limit:
                        raise ValidationError(f'amount greater than limit [{limit}]')
                else:
                    if not(sale_leader) and record.amount_total > limit:
                        raise ValidationError(f'amount greater than limit [{limit}]')
            else:
                # raise ValidationError("enable allow limit")
                return super().action_confirm()

        return super().action_confirm()

