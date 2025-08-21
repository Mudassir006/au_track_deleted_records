import io
import base64
import pyscreenshot as ImageGrab
from odoo import models, api

EXCLUDED_MODELS = [
    # Odoo Technical Models
    'ir.attachment',  # System attachments (binary data)
    'ir.logging',  # Logging model itself
    'ir.ui.view',  # Views, since they're system configs
    'ir.module.module',  # Installed modules (can cause recursion)
    'ir.model.data',  # Data registry for XML records
    'bus.bus',  # Internal notification bus
    'mail.message',  # Mail messages (too many rows)
    'mail.followers',
    'ir.actions.server',  # Auto-generated followers

    # Accounting-related logs (lines only, parents already logged)
    'account.move.line',  # Child lines of invoices/journals
    'account.payment.line',  # Child lines for payments

    # Sales & Purchase child lines
    'sale.order.line',  # Captured via sale.order
    'purchase.order.line',  # Captured via purchase.order

    # Stock-related child lines
    'stock.move.line',  # Captured via stock.move
    'stock.quant',  # Auto-managed quantities
    'stock.valuation.layer',  # Automatically generated valuation entries

    # M2M / intermediate / auto-managed tables
    'res.partner.bank',  # Auto-created bank accounts
    'res.partner.industry',  # Lookup tables
    'res.currency.rate',
    'ir.actions.server',
    'ir.ui.menu',# Auto-updated currency rates

    # Logging module itself
    'deleted.records.log',  # Avoid recursion
]


class BaseModel(models.AbstractModel):
    _inherit = 'base'

    def unlink(self):
        if self._name not in EXCLUDED_MODELS:
            for rec in self:
                try:
                    # Take screenshot before deleting record
                    image = ImageGrab.grab()
                    img_bytes = io.BytesIO()
                    image.save(img_bytes, format='PNG')
                    screenshot_data = base64.b64encode(img_bytes.getvalue())

                    self.env['deleted.records.log'].create({
                        'name': rec.display_name,
                        'model_name': self._name,
                        'record_id': rec.id,
                        'deleted_by': self.env.user.id,
                        'data_snapshot': rec.read()[0] if rec.exists() else "",
                        'screenshot': screenshot_data,
                    })
                except Exception as e:
                    # If screenshot or logging fails, skip silently
                    _logger = self.env['ir.logging']
                    _logger.create({
                        'name': 'Deleted Record Logger',
                        'type': 'server',
                        'level': 'ERROR',
                        'message': str(e),
                        'path': 'base_inherit.py',
                        'func': 'unlink',
                        'line': '35',
                    })

        return super(BaseModel, self).unlink()
