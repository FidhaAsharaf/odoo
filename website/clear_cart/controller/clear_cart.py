# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request

class WebsiteCartClear(http.Controller):

    @http.route(['/shop/cart/clear'], type='http', auth="public", website=True)
    def clear_cart(self):
        order = request.website.sale_get_order()
        if order:
            order.order_line.unlink()
        return request.redirect('/shop/cart')