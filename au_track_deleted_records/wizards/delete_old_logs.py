from odoo import models, fields, api
from odoo.exceptions import UserError

class DeleteLogWizard(models.TransientModel):
    _name = 'delete.log.wizard'
    _description = 'Delete Deleted Records Log Wizard'

    delete_until = fields.Date(string="Delete Logs Until", required=True)

    def action_delete_logs(self):
        if not self.delete_until:
            raise UserError("Please select a date.")

        logs = self.env['deleted.records.log'].search([
            ('create_date', '<=', self.delete_until)
        ])

        count = len(logs)
        logs.unlink()

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Deleted Logs',
                'message': f'{count} logs deleted successfully.',
                'type': 'success',
                'sticky': False,
            }
        }
