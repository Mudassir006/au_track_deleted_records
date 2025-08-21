from odoo import models, fields, api, _


class DeletedLog(models.Model):
    _name = "deleted.records.log"
    _description = "Deleted Records Log"
    _order = "deleted_on desc"

    name = fields.Char(string="Record Name")
    model_name = fields.Char(string="Model Name")
    record_id = fields.Integer(string="Record ID")
    deleted_by = fields.Many2one('res.users', string="Deleted By")
    deleted_on = fields.Datetime(string="Deleted On", default=fields.Datetime.now)
    screenshot = fields.Binary(string="Screenshot")
    data_snapshot = fields.Text(string="Data Snapshot")
