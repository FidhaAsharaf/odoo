# -*- coding: utf-8 -*-
from odoo import fields, models

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    sale_user_type = fields.Selection([
        ('admin', 'Admin'),
        ('sale_leader', 'Sale Leader'),
    ],string="Sale User Type", config_parameter='task1.sale_user_type', default='admin')

    allow_limit = fields.Boolean(string="Allow limit", config_parameter='task1.allow_limit', default=False)
    limit = fields.Float(string="Limit",config_parameter='task1.limit', default=0)