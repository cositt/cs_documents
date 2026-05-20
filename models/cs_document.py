# -*- coding: utf-8 -*-
from odoo import _, api, fields, models


class CsDocument(models.Model):
    _name = 'cs.document'
    _description = 'Documento clínico / administrativo del residente'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'date desc, id desc'

    name = fields.Char(
        string='Referencia',
        compute='_compute_name',
        store=True,
        readonly=False,
    )
    resident_id = fields.Many2one(
        'cs.resident',
        string='Residente',
        required=True,
        index=True,
        tracking=True,
        ondelete='restrict',
    )
    document_type = fields.Selection(
        [
            ('contrato', 'Contrato de ingreso'),
            ('consentimiento', 'Consentimiento informado'),
            ('informe_medico', 'Informe médico'),
            ('dni', 'DNI / Pasaporte'),
            ('autorizacion', 'Autorización'),
            ('alta', 'Informe de alta'),
            ('judicial', 'Documentación judicial'),
            ('otro', 'Otro'),
        ],
        string='Tipo de documento',
        required=True,
        tracking=True,
    )
    state = fields.Selection(
        [
            ('pendiente', 'Pendiente'),
            ('recibido', 'Recibido'),
            ('firmado', 'Firmado'),
            ('caducado', 'Caducado'),
        ],
        string='Estado',
        default='pendiente',
        required=True,
        tracking=True,
    )
    date = fields.Date(
        string='Fecha',
        default=fields.Date.context_today,
        tracking=True,
    )
    expiry_date = fields.Date(string='Fecha de caducidad', tracking=True)
    attachment_ids = fields.Many2many(
        'ir.attachment',
        'cs_document_attachment_rel',
        'document_id',
        'attachment_id',
        string='Archivos adjuntos',
    )
    notes = fields.Text(string='Observaciones')
    company_id = fields.Many2one(
        'res.company',
        string='Compañía',
        required=True,
        default=lambda self: self.env.company,
        index=True,
    )

    @api.depends('resident_id', 'document_type')
    def _compute_name(self):
        type_labels = dict(self._fields['document_type'].selection)
        for rec in self:
            if rec.resident_id and rec.document_type:
                label = type_labels.get(rec.document_type, rec.document_type)
                rec.name = f"{label} — {rec.resident_id.name}"
            else:
                rec.name = _('Nuevo documento')
