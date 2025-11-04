from odoo import fields, models

class ResUsers(models.Model):
    _inherit = 'res.users'

    task_limit = fields.Integer(
        string='Open Task Limit',
        default=0
    )