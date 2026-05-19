from flask import render_template, request, redirect, url_for, flash, session
from models import db, Usuario, Medico, Paciente, Consulta


def registrar_rutas(app):

    # ---------------- LOGIN ----------------

    @app.route('/')
    def inicio():
        return redirect('/login')


    @app.route('/registro', methods=['GET', 'POST'])
    def registro():

        if request.method == 'POST':

            usuario = request.form['usuario']
            password = request.form['password']

            nuevo = Usuario(
                usuario=usuario,
                password=password
            )

            db.session.add(nuevo)
            db.session.commit()

            flash('Usuario registrado')
            return redirect('/login')

        return render_template('registro.html')


    @app.route('/login', methods=['GET', 'POST'])
    def login():

        if request.method == 'POST':

            usuario = request.form['usuario']
            password = request.form['password']

            user = Usuario.query.filter_by(
                usuario=usuario,
                password=password
            ).first()

            if user:
                session['usuario'] = usuario
                return redirect('/dashboard')

            flash('Datos incorrectos')

        return render_template('login.html')


    @app.route('/logout')
    def logout():

        session.clear()
        return redirect('/login')


    # ---------------- DASHBOARD ----------------

    @app.route('/dashboard')
    def dashboard():

        if 'usuario' not in session:
            return redirect('/login')

        return render_template('dashboard.html')


    # ---------------- MEDICOS ----------------

    @app.route('/medicos')
    def medicos():

        datos = Medico.query.all()
        return render_template('medicos.html', medicos=datos)


    @app.route('/agregar_medico', methods=['POST'])
    def agregar_medico():

        nombre = request.form['nombre']
        especialidad = request.form['especialidad']
        telefono = request.form['telefono']
        correo = request.form['correo']

        nuevo = Medico(
            nombre=nombre,
            especialidad=especialidad,
            telefono=telefono,
            correo=correo
        )

        db.session.add(nuevo)
        db.session.commit()

        flash('Médico agregado')
        return redirect('/medicos')


    @app.route('/eliminar_medico/<int:id>')
    def eliminar_medico(id):

        medico = Medico.query.get(id)

        db.session.delete(medico)
        db.session.commit()

        flash('Médico eliminado')

        return redirect('/medicos')


    # ---------------- PACIENTES ----------------

    @app.route('/pacientes')
    def pacientes():

        datos = Paciente.query.all()
        return render_template('pacientes.html', pacientes=datos)


    @app.route('/agregar_paciente', methods=['POST'])
    def agregar_paciente():

        nombre = request.form['nombre']
        edad = request.form['edad']
        direccion = request.form['direccion']
        telefono = request.form['telefono']

        nuevo = Paciente(
            nombre=nombre,
            edad=edad,
            direccion=direccion,
            telefono=telefono
        )

        db.session.add(nuevo)
        db.session.commit()

        flash('Paciente agregado')

        return redirect('/pacientes')


    @app.route('/eliminar_paciente/<int:id>')
    def eliminar_paciente(id):

        paciente = Paciente.query.get(id)

        db.session.delete(paciente)
        db.session.commit()

        flash('Paciente eliminado')

        return redirect('/pacientes')


    # ---------------- CONSULTAS ----------------

    @app.route('/consultas')
    def consultas():

        consultas = Consulta.query.all()
        medicos = Medico.query.all()
        pacientes = Paciente.query.all()

        return render_template(
            'consultas.html',
            consultas=consultas,
            medicos=medicos,
            pacientes=pacientes
        )


    @app.route('/agregar_consulta', methods=['POST'])
    def agregar_consulta():

        fecha = request.form['fecha']
        diagnostico = request.form['diagnostico']
        tratamiento = request.form['tratamiento']
        id_medico = request.form['id_medico']
        id_paciente = request.form['id_paciente']

        nueva = Consulta(
            fecha=fecha,
            diagnostico=diagnostico,
            tratamiento=tratamiento,
            id_medico=id_medico,
            id_paciente=id_paciente
        )

        db.session.add(nueva)
        db.session.commit()

        flash('Consulta agregada')

        return redirect('/consultas')


    @app.route('/eliminar_consulta/<int:id>')
    def eliminar_consulta(id):

        consulta = Consulta.query.get(id)

        db.session.delete(consulta)
        db.session.commit()

        flash('Consulta eliminada')

        return redirect('/consultas')