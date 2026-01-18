from odoo import fields, models

class EstatePropertyTags(models.Model):
    _name = "estate.property.tags"
    _description = "This is the estate property tags"

    name = fields.Char(required=True)