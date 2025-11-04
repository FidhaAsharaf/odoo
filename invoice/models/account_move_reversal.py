from odoo import models, fields, api, _

class AccountMoveReversal(models.TransientModel):
    _inherit = 'account.move.reversal'

    def reverse_moves(self, is_modify=False):

        result = super(AccountMoveReversal, self).reverse_moves(is_modify=is_modify)

        for move in self.move_ids:
            if move.picking_id:
                # self.env['stock.return.picking'].action_create_returns_all()
                # move.picking_id.action_create_returns_all()



                return {
                    'name': _('Return Picking'),
                    'type': 'ir.actions.act_window',
                    'res_model': 'stock.return.picking',
                    'view_mode': 'form',
                    'target': 'new',
                    'context': {
                        'default_picking_id': move.picking_id.id,
                    },
                }



        return result


