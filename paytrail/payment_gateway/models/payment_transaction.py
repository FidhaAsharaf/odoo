from odoo import models


class PaymentTransactionPaytrail(models.Model):
    _inherit = "payment.transaction"

    def _get_specific_processing_values(self, processing_values):
        if self.provider_code == "paytrail":
            return_url = self.provider_id._paytrail_force_https_url("/payment/paytrail/return")
            cancel_url = self.provider_id._paytrail_force_https_url("/payment/paytrail/cancel")
            callback_url = self.provider_id._paytrail_force_https_url("/payment/paytrail/callback")

            values = {
                "reference": self.reference,
                "amount": self.amount,
                "currency": "EUR",
                "partner_email": self.partner_id.email or "test@example.com",
                "return_url": return_url,
                "cancel_url": cancel_url,
                "callback_url": callback_url,
            }

            response = self.provider_id._paytrail_make_request(values)
            redirect_url = response.get("href")

            redirect_form_html = self.env["ir.ui.view"]._render_template(
                "payment_gateway.payment_paytrail_redirect_form",
                {"redirect_url": redirect_url}
            )

            processing_values.update({"redirect_form_html": redirect_form_html})
            return processing_values

        return super()._get_specific_processing_values(processing_values)


    def _handle_notification_data(self, provider_code, data):
        if provider_code != "paytrail":
            return super()._handle_notification_data(provider_code, data)

        reference = data.get("checkout-reference")
        status = data.get("checkout-status")

        tx = self.search([("reference", "=", reference)], limit=1)
        if not tx:
            raise ValueError(f"Transaction not found for reference {reference}")

        if status == "ok":
            tx._set_done()
        elif status in ["fail", "cancel"]:
            tx._set_canceled()
        elif status in ["pending", "delayed"]:
            tx._set_pending()
        else:
            tx._set_error(f"Unknown Paytrail status: {status}")