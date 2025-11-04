from odoo import http
from odoo.http import request

class WeatherController(http.Controller):

    @http.route('/weather/company_location', type='json', auth='user')
    def get_company_location(self):
        company = request.env.company
        return {
            'lat': company.latitude,
            'lon': company.longitude,
        }

