from odoo import fields, models
from dateutil.relativedelta import relativedelta

class EstateProperty(models.Model):
    _name = "estate.property"
    _description = "This is the estate property"

    name = fields.Char("Estate Name", required=True)
    description = fields.Text("Description")
    postal_code = fields.Char("Postal Code")
    date_availability = fields.Date("Date Available",copy=False, default=lambda self: fields.Date.today() + relativedelta(months=3))
    expected_price = fields.Float("Expected Price",required=True)
    selling_price = fields.Float("Selling Price",copy=False)
    bedrooms = fields.Integer("Bedrooms",default=2)
    living_area = fields.Integer("Living Rooms")
    facades = fields.Integer("Facades")
    garage = fields.Boolean("Garages")
    garden = fields.Boolean("Gardens")
    garden_area = fields.Integer("Gardens")
    garden_orientation = fields.Selection([("north", "North"), ("south", "South"), ("east", "East"), ("west", "West")])
    active = fields.Boolean(default=True)
    state= fields.Selection(
        [('new','New'),('offer_received','Offer Received'),('offer_accepted','Offer Accepted'),('sold','Sold'),('cancel','cancelled')],copy=False ,default="new")
    property_type_id = fields.Many2one("estate.property.type", string="Property Type")
    salesperson_id= fields.Many2one("res.users", string="Salesperson",default=lambda self: self.env.user)
    buyer_id= fields.Many2one("res.partner", string="Buyer",copy=False)
    country_id = fields.Many2one("res.country", string="Country")
    states_id=fields.Many2one("res.country.state",string="States")
    tags_ids = fields.Many2many("estate.property.tags", string="Tags")
    offer_ids = fields.One2many(comodel_name="estate.property.offer", inverse_name="property_id",string="Offer")

    # name = fields.Char("Estate Property", required=True),
    # postal_code = fields.Char("Postal Code"),
    # city = fields.Char("City"),
    # date_availability = fields.Date("Date"),
    # expected_price = fields.Float("Expected Price",required=True),
    # selling_price = fields.Float("Selling Price"),
    # bedrooms = fields.Integer("Bedrooms"),
    # living_area = fields.Integer("Living Area"),
    # garage = fields.Boolean("Garage"),
    #garden_orientation = fields.Selection([("north", "North"),("south", "South"),("east", "East"),("west", "West")])
