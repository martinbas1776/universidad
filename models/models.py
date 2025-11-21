# -*- coding: utf-8 -*-
from odoo import models, fields

class Facultad(models.Model):
    _name = 'universidad.facultad'
    _description = 'Facultad'
    _rec_name = 'nombre'

    nombre = fields.Char(string="Nombre de la Facultad", required=True)
    profesor_ids = fields.One2many('universidad.profesor', 'facultad_id', string="Profesores")

class Profesor(models.Model):
    _name = 'universidad.profesor'
    _description = 'Profesor'
    _rec_name = 'nombre'

    nombre = fields.Char(string="Nombre del Profesor", required=True)
    facultad_id = fields.Many2one('universidad.facultad', string="Facultad", required=True, ondelete='cascade')
    asignatura_ids = fields.One2many('universidad.asignatura', 'profesor_id', string="Asignaturas que imparte")

class Asignatura(models.Model):
    _name = 'universidad.asignatura'
    _description = 'Asignatura'
    _rec_name = 'nombre'

    nombre = fields.Char(string="Nombre de la Asignatura", required=True)
    creditos = fields.Integer(string="Créditos", required=True, default=6)
    
    profesor_id = fields.Many2one('universidad.profesor', string="Profesor que la imparte", required=True, ondelete='restrict')