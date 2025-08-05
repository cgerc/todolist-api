
from flask import Flask, jsonify

app= Flask (__name__)
# Suponiendo que todos es una lista definida en otra parte del código
todos = []

@app.route('/todos/<int:position>', methods=['DELETE'])
def delete_todo(position):
    # Verificar si la posición es válida
    if 0 <= position < len(todos):
        # Eliminar la tarea en la posición especificada
        todos.pop(position)
        # Devolver la lista de todos actualizada como JSON
        return jsonify(todos)
    else:
        # Devolver error si la posición no es válida
        return jsonify({"error": "Posición inválida"}), 400