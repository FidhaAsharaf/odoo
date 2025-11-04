from odoo import models, fields , api
from datetime import date,datetime
from odoo.exceptions import ValidationError


class StockPicking(models.Model):
    _inherit = 'stock.picking'


    def button_validate(self):
        for record in self:
            total_weight = sum(line.product_id.weight for line in record.move_line_ids)
            print(total_weight)
            heavy_rack = self.env.ref('quick_task_2.location_demo')

            if total_weight > 20:

                # heavy_rack = self.env['stock.location'].search([('name', '=', 'Heavy Rack')], limit=1)
                # if not heavy_rack:
                #     heavy_rack = self.env['stock.location'].create({
                #             'name': 'Heavy Rack',
                #             'usage': 'internal',
                #
                #         })
                record.location_dest_id = heavy_rack.id
                record.move_ids.location_final_id = heavy_rack.id
        return super(StockPicking, self).button_validate()






