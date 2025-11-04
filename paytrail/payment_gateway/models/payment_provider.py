import hashlib
import hmac
import json
import uuid
import requests
from datetime import datetime, timezone
from urllib.parse import urlparse, urlunparse

from odoo import fields, models


class PaymentProviderPaytrail(models.Model):
    _inherit = "payment.provider"

    code = fields.Selection(
        selection_add=[("paytrail", "Paytrail")],
        ondelete={"paytrail": "set default"},
    )
    paytrail_merchant_id = fields.Char(string="Merchant ID")
    paytrail_secret_key = fields.Char(
        string="Secret Key",
    )



    def _paytrail_force_https_url(self, path: str) -> str:
        base_url = self.get_base_url()
        parsed = urlparse(base_url)
        scheme = "https"

        if parsed.hostname in ["localhost", "127.0.0.1"]:
            netloc = "b706e2ed1428.ngrok-free.app"
        else:
            netloc = parsed.netloc

        return urlunparse((scheme, netloc, path, "", "", ""))

    def _paytrail_make_request(self, values):
        self.ensure_one()
        url = "https://services.paytrail.com/payments"
        headers, body = self._paytrail_prepare_headers(values)
        body_str = json.dumps(body, separators=(",", ":"))

        response = requests.post(url, headers=headers, data=body_str)
        response.raise_for_status()
        return response.json()

    def _paytrail_prepare_headers(self, values):
        nonce = str(uuid.uuid4())
        timestamp = datetime.now(timezone.utc).isoformat()

        headers = {
            "checkout-account": self.paytrail_merchant_id,
            "checkout-algorithm": "sha256",
            "checkout-method": "POST",
            "checkout-nonce": nonce,
            "checkout-timestamp": timestamp,
            "platform-name": "odoo",
            "content-type": "application/json; charset=utf-8",
        }

        body = {
            "stamp": str(uuid.uuid4()),
            "reference": values.get("reference"),
            "amount": int(values.get("amount") * 100),
            "currency": "EUR",
            "language": "FI",
            "items": [
                {
                    "unitPrice": int(values.get("amount") * 100),
                    "units": 1,
                    "vatPercentage": 24,
                    "productCode": values.get("reference") or "OD-ORDER",
                    "stamp": str(uuid.uuid4()),
                }
            ],
            "customer": {"email": values.get("partner_email") or "test@example.com"},
            "redirectUrls": {
                "success": values.get("return_url"),
                "cancel": values.get("cancel_url"),
            },
            "callbackUrls": {
                "success": values.get("callback_url"),
                "cancel": values.get("callback_url"),
            },
        }

        signature_payload = "\n".join(
            f"{k}:{headers[k]}" for k in sorted(headers.keys()) if k.startswith("checkout-")
        )
        signature_payload += "\n" + json.dumps(body, separators=(",", ":"))

        signature = hmac.new(
            self.paytrail_secret_key.encode("utf-8"),
            signature_payload.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest().upper()

        headers["signature"] = signature
        return headers, body
