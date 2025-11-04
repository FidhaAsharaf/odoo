# from odoo import fields, models
#
# class ProductBrand(models.Model):
#     _inherit = "product.template"
#
#     brand = fields.Char(string="Brand")
# #
# # class ProductProduct(models.Model):
# #     _inherit = "product.product"
# #
# #     brand = fields.Char(related="product_tmpl_id.brand", store=True)
from odoo import api, fields, models

class ProductTemplate(models.Model):
    _inherit = "product.template"

    brand = fields.Char(string="Brand")

class ProductProduct(models.Model):
    _inherit = "product.product"

    brand = fields.Char(store=True)

    @api.model
    def _load_pos_data_fields(self, config_id):
        data = super()._load_pos_data_fields(config_id)
        data += ['brand']
        return data