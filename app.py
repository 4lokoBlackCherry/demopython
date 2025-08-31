import streamlit as st
import sqlite3

# Conexión a la base de datos SQLite
conn = sqlite3.connect('viajes.db')
c = conn.cursor()

# Crear tabla si no existe
c.execute('''CREATE TABLE IF NOT EXISTS viajes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    destino TEXT NOT NULL,
    fecha TEXT NOT NULL,
    precio REAL NOT NULL
)''')
conn.commit()

# Funciones CRUD

def agregar_viaje(destino, fecha, precio):
    c.execute('INSERT INTO viajes (destino, fecha, precio) VALUES (?, ?, ?)', (destino, fecha, precio))
    conn.commit()

def obtener_viajes():
    c.execute('SELECT * FROM viajes')
    return c.fetchall()

def actualizar_viaje(id, destino, fecha, precio):
    c.execute('UPDATE viajes SET destino=?, fecha=?, precio=? WHERE id=?', (destino, fecha, precio, id))
    conn.commit()

def eliminar_viaje(id):
    c.execute('DELETE FROM viajes WHERE id=?', (id,))
    conn.commit()

# Interfaz Streamlit
st.title('CRUD de Viajes')

menu = st.sidebar.selectbox('Menú', ['Agregar', 'Ver', 'Actualizar', 'Eliminar'])

if menu == 'Agregar':
    st.subheader('Agregar Viaje')
    destino = st.text_input('Destino')
    fecha = st.date_input('Fecha')
    precio = st.number_input('Precio', min_value=0.0)
    if st.button('Agregar'):
        agregar_viaje(destino, str(fecha), precio)
        st.success('Viaje agregado correctamente')

elif menu == 'Ver':
    st.subheader('Lista de Viajes')
    viajes = obtener_viajes()
    st.table(viajes)

elif menu == 'Actualizar':
    st.subheader('Actualizar Viaje')
    viajes = obtener_viajes()
    ids = [v[0] for v in viajes]
    id = st.selectbox('ID del viaje', ids)
    destino = st.text_input('Nuevo destino')
    fecha = st.date_input('Nueva fecha')
    precio = st.number_input('Nuevo precio', min_value=0.0)
    if st.button('Actualizar'):
        actualizar_viaje(id, destino, str(fecha), precio)
        st.success('Viaje actualizado correctamente')

elif menu == 'Eliminar':
    st.subheader('Eliminar Viaje')
    viajes = obtener_viajes()
    ids = [v[0] for v in viajes]
    id = st.selectbox('ID del viaje a eliminar', ids)
    if st.button('Eliminar'):
        eliminar_viaje(id)
        st.success('Viaje eliminado correctamente')

conn.close()
