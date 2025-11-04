# -*- coding: utf-8 -*-
from odoo import models, fields

class ResCompany(models.Model):
    _inherit = "res.company"

    latitude = fields.Float(string="Latitude")
    longitude = fields.Float(string="Longitude")
