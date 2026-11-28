# -*- coding: utf-8 -*-
from odoo import models, fields


class MiTarea(models.Model):
    _name = 'mi_primer_modulo.tarea'
    _description = 'Tarea de práctica en Odoo 18'

    name = fields.Char(string='Título', required=True)
    descripcion = fields.Text(string='Descripción')
    completada = fields.Boolean(string='Completada', default=False)
    prioridad = fields.Integer(string='Prioridad', default=1)