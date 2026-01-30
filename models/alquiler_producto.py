from odoo import models, fields, api
from odoo.exceptions import UserError
from datetime import timedelta


class AlquilerProducto(models.Model):
    _name = 'alquiler.producto'
    _description = 'Gestión de Alquiler de Productos'
    _rec_name = 'product_id'

    # -------------------------
    # Campos principales
    # -------------------------
    customer_id = fields.Many2one(
        'res.partner',
        string='Cliente',
        required=True
    )

    product_id = fields.Many2one(
        'product.product',
        string='Producto',
        required=True
    )

    fecha_inicio = fields.Date(
        string='Fecha de inicio',
        default=fields.Date.context_today,
        required=True
    )

    fecha_fin = fields.Date(
        string='Fecha de fin',
        compute='_compute_fecha_fin',
        store=True
    )

    estado = fields.Selection(
        [
            ('en_alquiler', 'En alquiler'),
            ('entregado', 'Entregado'),
            ('no_entregado', 'No entregado'),
        ],
        string='Estado',
        default='en_alquiler',
        required=True
    )

    observaciones = fields.Text(
        string='Observaciones'
    )

    @api.onchange('product_id')
    def _onchange_product_id(self):
        if self.product_id:
            alquiler_activo = self.env['alquiler.producto'].search([
                ('product_id', '=', self.product_id.id),
                ('estado', '=', 'en_alquiler')
            ], limit=1)

            if alquiler_activo:
                raise UserError(
                    'El producto seleccionado no está disponible '
                    'porque ya se encuentra en alquiler.'
                )

    @api.depends('fecha_inicio')
    def _compute_fecha_fin(self):
        for record in self:
            if record.fecha_inicio:
                record.fecha_fin = record.fecha_inicio + timedelta(days=30)
            else:
                record.fecha_fin = False
