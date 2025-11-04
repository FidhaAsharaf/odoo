from odoo import models, fields, api
from odoo.exceptions import ValidationError

class AccountMove(models.Model):
    _inherit = 'account.move'

    def action_post(self):

        other_bills = self.search([
                ('id', '!=', self.id),
                ('partner_id', '=', self.partner_id.id),
                ('purchase_id.partner_ref', '=', self.purchase_id.partner_ref),
                ('state', 'in', ('draft', 'posted')),
                ('amount_total', '=', self.amount_total)
            ])
        if other_bills:
            raise ValidationError("another vendor bill with same Vendor, Vendor Ref, and Total exists")
        else:
            return super().action_post()