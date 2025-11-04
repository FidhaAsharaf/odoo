from odoo import api, fields, models


class ProductProduct(models.Model):
    _inherit = "product.product"

    quality_level = fields.Integer(store=True,default=1)