#!/usr/bin/env python3
import os
from graphviz import Digraph

# Inspecciona los archivos clave y extrae su estructura de dependencias
files = [
    'arquitectura_orbit.png',
    'analisis_arquitectura_orbit.docx'
]

# Crea un script en Python que genere un diagrama visual del flujo de datos
graph = Digraph(comment='Flujo de Datos Ranuk_Orbit')
for file in files:
    graph.node(file)
    graph.edge('arquitectura_orbit.py', file)

# Guarda el gráfico en formato PNG
graph.render('arquitectura_orbit', view=True)
