from flask import Flask, request, jsonify

app = Flask(__name__)

students = []

# Crear estudiante
@app.route('/students', methods=['POST'])
def create_student():
    data = request.get_json()

    student = {
        "id": len(students) + 1,
        "nombre": data["nombre"],
        "apellido": data["apellido"],
        "correo": data["correo"]
    }

    students.append(student)

    return jsonify(student), 201

# Listar estudiantes
@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

# Obtener estudiante por ID
@app.route('/students/<int:id>', methods=['GET'])
def get_student(id):
    for student in students:
        if student["id"] == id:
            return jsonify(student)

    return jsonify({"mensaje": "Estudiante no encontrado"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
    
    # Cambio para prueba de pipeline CI/CD
    
    # Prueba para video