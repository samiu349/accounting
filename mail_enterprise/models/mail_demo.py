from odoo import models, fields


class MailEnterpriseDemo(models.Model):
    _name = "mail.enterprise.demo"
    _description = "Mail Enterprise Demo"

    name = fields.Char(string="Subject", required=True)
    partner_id = fields.Many2one("res.partner", string="Customer")
    date = fields.Date(string="Date", default=fields.Date.context_today)
    amount = fields.Monetary(string="Amount")
    currency_id = fields.Many2one(
        "res.currency",
        string="Currency",
        default=lambda self: self.env.company.currency_id.id,
        required=True,
    )
    state = fields.Selection(
        [
            ("draft", "Draft"),
            ("sent", "Sent"),
            ("done", "Done"),
        ],
        default="draft",
        string="Status",
    )
