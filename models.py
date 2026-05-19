from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Tabla usuarios
class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    usuario = db.Column(db.String(100), nullable=False)
    password = db.Column(db.String(100), nullable=False)


# Tabla médicos
class Medico(db.Model):
    id_medico = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    especialidad = db.Column(db.String(100), nullable=False)
    telefono = db.Column(db.String(20))
    correo = db.Column(db.String(100))

    consultas = db.relationship('Consulta', backref='medico')


# Tabla pacientes
class Paciente(db.Model):
    id_paciente = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    edad = db.Column(db.Integer)
    direccion = db.Column(db.String(200))
    telefono = db.Column(db.String(20))

    consultas = db.relationship('Consulta', backref='paciente')


# Tabla consultas
class Consulta(db.Model):
    id_consulta = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.String(50))
    diagnostico = db.Column(db.String(200))
    tratamiento = db.Column(db.String(200))

    id_medico = db.Column(
        db.Integer,
        db.ForeignKey('medico.id_medico')
    )

    id_paciente = db.Column(
        db.Integer,
        db.ForeignKey('paciente.id_paciente')
    )