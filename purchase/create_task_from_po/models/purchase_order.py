from odoo import models,fields


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    def button_confirm(self):
        for order in self:
            project = None
            for line in order.order_line:
                if line.product_id.project_id:
                    project = line.product_id.project_id
                    break

            if project:
                total_quantity = sum(line.product_qty for line in order.order_line)
                total_value = sum(line.price_total for line in order.order_line)
                product_names = (line.product_id.name for line in order.order_line)
                    # print(line.product_qty)
                task = self.env['project.task'].create({
                'name': f'Purchase Confirmed – [{order.name}]',
                'stage_id': self._get_in_progress(project),
                'project_id': project.id,
                'description': f'total quantity: {total_quantity},total value: {total_value} ',

                })
                task.message_post(body=f'Project task created for linked materials {product_names}.')
                for line in order.order_line:
                    self.env['project.task'].create({
                        'name': f'sub task – [{line.product_id.name}]',
                        'parent_id': task.id,
                        'project_id' : project.id,
                        'description': f'total quantity: {line.product_qty},total value: {line.price_total} ',

                    })



        return super().button_confirm()

    def _get_in_progress(self, project):
        stage = self.env['project.task.type'].search([('project_ids', 'in', project.id),('name', '=', 'In Progress')], limit=1)
        if stage:
            return stage.id
        else:
            return False