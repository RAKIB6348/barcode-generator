# -*- coding: utf-8 -*-

from odoo import models, fields, api



class SaleOrder(models.Model):
    _inherit = 'sale.order'

    barcode = fields.Char(string='Barcode')


    @api.model
    def create(self, vals):
        res = super().create(vals)
        res.barcode = res.date_order.date().strftime("%Y%m%d") + res.name

        return res

