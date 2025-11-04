from odoo import models, fields, api

class AccountMove(models.Model):
    _inherit = 'account.move'

    source_location_id = fields.Many2one('stock.location',string="Source Location",default=lambda self: self.env.ref('stock.stock_location_stock'))
    destination_location_id = fields.Many2one('stock.location',string="Destination Location",default=lambda self: self.env.ref('stock.stock_location_customers'))
    # picking_type_id = fields.Many2one('stock.picking.type', 'Operation Type')
    picking_id = fields.Many2one('stock.picking',string='picking')
    # move_ids=fields.Many2many('stock.move')
    def action_post(self):

        if self.move_type == 'out_invoice':
            picking_type = self.env['stock.picking.type'].search([('code', '=', 'outgoing'),('warehouse_id.company_id', '=', self.company_id.id)], limit=1)
        # elif self.move_type == 'out_refund':
        # #  else:
        #     picking_type = self.env['stock.picking.type'].search([('code', '=', 'incoming'),('warehouse_id.company_id', '=', self.company_id.id)], limit=1)
            # source = self.destination_location_id
            # dest = self.source_location_id
        else:
            return super(AccountMove, self).action_post()

        if self.picking_id:
            existing_moves = {}
            for move in self.picking_id.move_ids:
                existing_moves[move.product_id.id] = move

            for line in self.invoice_line_ids:
                if line.product_id.id in existing_moves:
                    move = existing_moves[line.product_id.id]
                    move.product_uom_qty = line.quantity
                else:
                    self.env['stock.move'].create({
                        'name': line.name,
                        'product_id': line.product_id.id,
                        'product_uom_qty': line.quantity,
                        'product_uom': line.product_uom_id.id,
                        'picking_id': self.picking_id.id,
                        'location_id': self.source_location_id.id,
                        'location_dest_id': self.destination_location_id.id,
                    })

        else:


            picking = self.env['stock.picking'].create({
                                'partner_id': self.partner_id.id,
                                'picking_type_id': picking_type.id,
                                'location_id': self.source_location_id.id,
                                'location_dest_id': self.env.ref('stock.stock_location_customers').id,
                                'move_type':'one',
                                # 'name': f'Transfer for {self.name}'
                            })
            self.picking_id = picking
            for line in self.invoice_line_ids:
                self.env['stock.move'].create({
                                'name': line.name,
                                'product_id': line.product_id.id,
                                'product_uom_qty': line.quantity,
                                'product_uom': line.product_uom_id.id,
                                'picking_id': self.picking_id.id,
                                'location_id': self.source_location_id.id,
                                'location_dest_id': self.env.ref('stock.stock_location_customers').id,

                            })

        self.env['stock.picking'].button_validate()
        self.picking_id.button_validate()


        invoice = super(AccountMove, self).action_post()
        return invoice


    # def _reverse_moves(self, default_values_list=None, cancel=False):
    #     print(self)
    #     reverse = super(AccountMove, self)._reverse_moves()
    #     old_source = self.source_location_id
    #     self.source_location_id = self.destination_location_id
    #     self.destination_location_id = old_source
    #     # if self.picking_id:
    #     #     return {
    #     #         'name': ('Return Picking'),
    #     #         'type': 'ir.actions.act_window',
    #     #         'res_model': 'stock.return.picking',
    #     #         'view_mode': 'form',
    #     #         'target': 'new',
    #     #         'context': {
    #     #             "default_picking_id": self.picking_id.id,
    #     #         }
    #     #     }
    #         # # self.env['stock.return.picking']._create_return()
    #         # print("ihhj", self.env['stock.return.picking'])
    #         # self.env['stock.return.picking'].action_create_returns_all()
    #         #
    #         # for move in self.move_ids:
    #         #     move.action_create_returns_all()
    #
    #     return reverse
    #
    #
    #
    # def refund_moves(self):
    #     if self.picking_id:
    #         print(self.picking_id.id)
    #         return {
    #             'name': ('Return Picking'),
    #             'type': 'ir.actions.act_window',
    #             'res_model': 'stock.return.picking',
    #             'view_mode': 'form',
    #             'target': 'new',
    #             'context': {
    #                 "default_picking_id": self.picking_id.id,
    #             }
    #         }
    #
    #     return super(AccountMove, self).refund_moves()
