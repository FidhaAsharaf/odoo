from odoo import http
from odoo.http import request

class PaytrailController(http.Controller):

    @http.route("/payment/paytrail/return", type="http", auth="public", csrf=False)
    def paytrail_return(self, **post):
        try:
            request.env["payment.transaction"].sudo()._handle_notification_data("paytrail", post)
        except Exception:
            return "Error processing transaction"
        return request.redirect("/payment/status")

    @http.route("/payment/paytrail/callback", type="http", auth="public", csrf=False)
    def paytrail_callback(self, **post):
        try:
            request.env["payment.transaction"].sudo()._handle_notification_data("paytrail", post)
        except Exception:
            return "Error processing callback"
        return "OK"

    @http.route("/payment/paytrail/cancel", type="http", auth="public", csrf=False)
    def paytrail_cancel(self, **get):
        try:
            request.env["payment.transaction"].sudo()._handle_notification_data("paytrail", get)
        except Exception:
            return "Error processing cancel"
        return request.redirect("/payment/status")
